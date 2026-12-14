import asyncio
import math
import re
from datetime import datetime
from urllib.parse import urljoin

from playwright.async_api import async_playwright
from jobs.common.job_parquet import BronzeSink

BASE_DOMAIN = "https://careerviet.vn"
CONCURRENCY = 10
CARD_SELECTOR = "div.jobs-side-list div.job-item"

# số danh mục: 14
CATEGORY_SLUGS = [
    ("Kế toán - Kiểm toán", "ke-toan-kiem-toan-c2"),
    ("Bán lẻ - Bán sỉ", "ban-le-ban-si-c30"),
    ("Nhân sự", "nhan-su-c22"),
    ("Thực phẩm - Đồ uống", "thuc-pham-do-uong-c21"),
    ("Công nghệ thông tin", "cntt-phan-mem-c1"),
    ("Tài chính - Đầu tư", "tai-chinh-dau-tu-c59"),
    ("Ngân hàng", "ngan-hang-c19"),
    ("Dịch vụ khách hàng", "dich-vu-khach-hang-c12"),
    ("Xây dựng", "xay-dung-c8"),
    ("Sản xuất - Vận hành sản xuất", "san-xuat-van-hanh-san-xuat-c25"),
    ("Quản lý - Điều hành", "quan-ly-dieu-hanh-c17"),
    ("Marketing", "tiep-thi-marketing-c4"),
    ("Luật - Pháp lý", "luat-phap-ly-c24"),
    ("Giáo dục - Đào tạo", "giao-duc-dao-tao-c13"),
]
CATEGORIES = [
    {"category_name": name,
     "base_url": f"{BASE_DOMAIN}/viec-lam/{slug}-vi.html",
     "page_url_template": f"{BASE_DOMAIN}/viec-lam/{slug}-trang-{{page}}-vi.html"}
    for name, slug in CATEGORY_SLUGS
]


def build_page_url(category, page_number):
    return category["base_url"] if page_number == 1 else category["page_url_template"].format(page=page_number)


# Một lần gọi Playwright cho toàn bộ các trường của mọi job card.
LISTING_JS = r"""
cards => cards.flatMap(card => {
    const link = card.querySelector('h2 a.job_link');
    if (!link) return [];
    const text = node => node?.innerText?.trim() || null;
    const times = card.querySelectorAll('.time time');
    return [{
        job_id: link.getAttribute('data-id'),
        job_title: text(link),
        job_url: link.getAttribute('href'),
        company: text(card.querySelector('.company-name')),
        salary: text(card.querySelector('.salary')),
        location: text(card.querySelector('.location')),
        expiration_date: text(times[0]),
        posted_date: text(times[1])
    }];
})
"""

# Một lần gọi Playwright cho toàn bộ các trường trang chi tiết.
DETAIL_JS = r"""
() => {
    const result = {experience: null, education: null, skills: [], description: null, requirements: null};
    const text = node => node?.innerText?.trim() || '';
    const value = s => {
        const i = s.indexOf(':');
        return i < 0 ? s : s.slice(i + 1).trim();
    };
    for (const item of document.querySelectorAll('.content_fck li')) {
        const s = text(item);
        if (result.experience === null && s.includes('Kinh nghiệm')) result.experience = value(s);
        if (result.education === null && s.includes('Bằng cấp')) result.education = value(s);
        if (result.experience !== null && result.education !== null) break;
    }
    result.skills = Array.from(document.querySelectorAll('.job-tags ul li a'), text).filter(Boolean);
    let foundDescription = false, foundRequirements = false;
    for (const section of document.querySelectorAll('div.detail-row')) {
        const title = text(section.querySelector('h2.detail-title')).replace(/\s+/g, ' ').toLowerCase();
        const isDescription = !foundDescription && title.includes('mô tả công việc');
        const isRequirements = !foundRequirements && title.includes('yêu cầu công việc');
        if (!isDescription && !isRequirements) continue;
        const children = section.querySelectorAll(':scope > div');
        const body = text(children[children.length - 1]) || null;
        if (isDescription) { result.description = body; foundDescription = true; }
        if (isRequirements) { result.requirements = body; foundRequirements = true; }
        if (foundDescription && foundRequirements) break;
    }
    return result;
}
"""


async def get_total_jobs(page):
    # Chỉ đọc metadata phân trang, không đọc từng trường của job.
    text = await page.locator("div.job-found-amout h1").first.text_content(timeout=15000)
    match = re.search(r"[\d,.]+", text or "")
    return int(match.group().replace(",", "").replace(".", "")) if match else None


async def extract_job_cards(page):
    return await page.locator(CARD_SELECTOR).evaluate_all(LISTING_JS)


async def crawl_job_detail(detail_page, job_url):
    defaults = {"experience": None, "education": None, "skills": [], "description": None, "requirements": None}
    if not job_url:
        return defaults
    try:
        await detail_page.goto(job_url, wait_until="domcontentloaded", timeout=30000)
        return await detail_page.evaluate(DETAIL_JS)
    except Exception as exc:
        print(f"[DETAIL ERROR] {job_url}: {exc}")
        return defaults


async def crawl_job(job_basic, context, semaphore, category_name, crawled_at):
    async with semaphore:
        detail_page = await context.new_page()
        try:
            url = urljoin(BASE_DOMAIN, job_basic["job_url"]) if job_basic["job_url"] else None
            detail = await crawl_job_detail(detail_page, url)
            return {"category_name": category_name, **job_basic, "job_url": url, **detail,
                    "source_name": "CareerViet", "crawled_at": crawled_at}
        finally:
            await detail_page.close()


async def open_listing(page, url):
    await page.goto(url, wait_until="domcontentloaded", timeout=60000)
    await page.locator(CARD_SELECTOR).first.wait_for(state="visible", timeout=15000)
    return await extract_job_cards(page)


async def crawl_category(listing_page, context, semaphore, category, crawled_at, sink):
    name = category["category_name"]
    try:
        first_cards = await open_listing(listing_page, build_page_url(category, 1))
        total_jobs = await get_total_jobs(listing_page)
        # Đếm cả card không hợp lệ để giữ đúng kích thước trang gốc.
        cards_per_page = await listing_page.locator(CARD_SELECTOR).count()
        if total_jobs is None or not cards_per_page:
            print(f"[ERROR] Không xác định được số trang: {name}")
            return 0
        total_pages = math.ceil(total_jobs / cards_per_page)
    except Exception as exc:
        print(f"[ERROR] {name}: {exc}")
        return 0

    collected = 0
    for number in range(1, total_pages + 1):
        try:
            cards = first_cards if number == 1 else await open_listing(listing_page, build_page_url(category, number))
        except Exception as exc:
            print(f"[LISTING ERROR] {name}, page {number}: {exc}")
            break
        if not cards:
            break
        tasks = [asyncio.create_task(crawl_job(basic, context, semaphore, name, crawled_at))
                 for basic in cards]
        try:
            for task in asyncio.as_completed(tasks):
                try:
                    result = await task
                except Exception as exc:
                    print(f"[TASK ERROR] {exc}")
                    continue
                if result is not None:
                    # Storage failures must propagate; never silently lose a crawled result.
                    await asyncio.to_thread(sink.add, result)
                    collected += 1
            await asyncio.to_thread(sink.flush)
        finally:
            for task in tasks:
                if not task.done():
                    task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
        print(f"[{name}] Page {number}/{total_pages} - {collected} observations")
    return collected


async def main():
    crawled_at = datetime.now().astimezone().isoformat(timespec="seconds")
    sink = await asyncio.to_thread(BronzeSink, "careerviet")
    collected = 0
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        try:
            context = await browser.new_context(locale="vi-VN", viewport={"width": 1920, "height": 1080},
                                                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36")
            listing_page = await context.new_page()
            semaphore = asyncio.Semaphore(CONCURRENCY)
            for category in CATEGORIES:
                collected += await crawl_category(listing_page, context, semaphore, category, crawled_at, sink)
        finally:
            await browser.close()
    await asyncio.to_thread(sink.flush)
    print(f"Total observations: {collected}\nOutput: s3://{sink.bucket}/{sink.prefix}")


if __name__ == "__main__":
    asyncio.run(main())