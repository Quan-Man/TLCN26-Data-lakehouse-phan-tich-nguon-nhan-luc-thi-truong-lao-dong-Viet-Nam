import asyncio
import re
from datetime import datetime
from urllib.parse import urljoin

from playwright.async_api import (
    async_playwright,
    TimeoutError as PlaywrightTimeoutError,
)
from jobs.common.job_parquet import BronzeSink

# CẤU HÌNH CHUNG
BASE_URL = "https://timviec365.vn"

MAX_RETRIES = 3
PAGE_TIMEOUT = 30000  # 30 seconds
CONCURRENCY = 10

# DANH SÁCH DANH MỤC CẦN CRAWL: 8
CATEGORIES = [
    {
        "category_name": "Điện - Điện tử",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-dien-dien-tu-c5v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-dien-dien-tu-c5v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Cơ khí - Chế tạo",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-co-khi-che-tao-c11v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-co-khi-che-tao-c11v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Công nghệ thông tin",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-it-phan-mem-c13v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-it-phan-mem-c13v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Biên dịch - Phiên dịch",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-bien-phien-dich-c22v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-bien-phien-dich-c22v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Kiến trúc - Thiết kế nội thất",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-kien-truc-tk-noi-that-c24v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-kien-truc-tk-noi-that-c24v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Thương mại điện tử",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-thuong-mai-dien-tu-c42v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-thuong-mai-dien-tu-c42v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Luật - Pháp lý",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-luat-phap-ly-c53v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-luat-phap-ly-c53v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Môi trường - Xử lý chất thải",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-moi-truong-xu-ly-chat-thai-c54v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-moi-truong-xu-ly-chat-thai-c54v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Quản trị kinh doanh",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-quan-tri-kinh-doanh-c20v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-quan-tri-kinh-doanh-c20v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Kế toán - Kiểm toán",
        "base_url": (
            "https://timviec365.vn/"
            "tim-viec-lam-ke-toan"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "tim-viec-lam-ke-toan"
            "?page={page}"
        ),
    },

    {
        "category_name": "Xây dựng",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-xay-dung-c4v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-xay-dung-c4v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Khách sạn - Nhà hàng",   
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-khach-san-nha-hang-c8v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-khach-san-nha-hang-c8v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Marketing",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-marketing-pr-c14v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-marketing-pr-c14v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Giáo dục - Đào tạo",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-giao-duc-dao-tao-c17v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-giao-duc-dao-tao-c17v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Y tế",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-y-te-duoc-c19v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-y-te-duoc-c19v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Logistics - Vận tải",
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-logistic-c129v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-logistic-c129v0"
            "?page={page}"
        ),
    },

    {
        "category_name": "Dệt may",  
        "base_url": (
            "https://timviec365.vn/"
            "viec-lam-det-may-da-giay-c23v0"
        ),
        "page_url_template": (
            "https://timviec365.vn/"
            "viec-lam-det-may-da-giay-c23v0"
            "?page={page}"
        ),
    },
]

# TẠO URL
def build_page_url(category,page_number):
    if page_number == 1:
        return category["base_url"]

    return category["page_url_template"].format(page=page_number)

# TEXT HELPERS
def clean_text(text):
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def clean_multiline_text(text):
    if not text: return ""
    lines = []

    for line in text.splitlines():
        line = re.sub(r"[ \t]+", " ", line).strip()

        if line:
            lines.append(line)

    return "\n".join(lines)

# LẤY TEXT AN TOÀN
async def get_text(locator, multiline=False):
    try:
        if await locator.count() == 0:
            return ""

        if multiline:
            text = await locator.first.text_content()
            return clean_multiline_text(text)

        text = await locator.first.inner_text()
        return clean_text(text)

    except Exception:
        return ""

# LẤY TRANG CUỐI ĐỂ XÁC ĐỊNH SỐ TRANG CẦN CRAWL
async def get_last_page(page) -> int:
    try:
        pagination_links = page.locator("li.pagi_pre_all a.link_page")
        count = await pagination_links.count()

        # Không có pagination
        if count == 0:
            print("Không có pagination.")
            print("last_page = 1")
            return 1

        page_numbers = set()

        # DUYỆT CÁC LINK
        for i in range(count):
            link = pagination_links.nth(i)

            # TEXT
            try:
                text = (await link.inner_text()).strip()

            except Exception:
                text = ""

            if text.isdigit():
                page_numbers.add(int(text))

            # HREF
            try:
                href = await link.get_attribute("href")

            except Exception:
                href = None

            if href:
                match = re.search(r"[?&]page=(\d+)", href)

                if match:
                    page_numbers.add(int(match.group(1)))

        if not page_numbers:
            print("Không tìm thấy số trang.")
            return 1

        last_page = max(page_numbers)
        return last_page

    except Exception as e:
        print(f"get_last_page error: {e}")
        return 1

# GET JOB CARDS
async def get_job_cards(page):
    selector = ("div.item_vl[data-newid]")
    cards = page.locator(selector)
    count = await cards.count()
    return cards, count

# PARSE JOB CARD
async def parse_job_card(card, category):
    try:
        # JOB ID
        job_id = await card.get_attribute("data-newid")

        if not job_id:
            return None

        # TITLE
        title_locator = card.locator("h2.box_title_new a.title_new")
        job_title = await get_text(title_locator)

        # URL
        href = await title_locator.get_attribute("href")

        if not href:
            return None

        job_url = urljoin(BASE_URL, href)

        # COMPANY
        company = await get_text(card.locator("a.name_com"))

        # LOCATION
        location = await get_text(card.locator(".job_city"))

        # SALARY
        salary = await get_text(card.locator(".job_money"))

        # EXPERIENCE
        experience = await get_text(card.locator(".item_catenew_exp"))
 
        # expiration_date
        expiration_date = await get_text(card.locator(".job_time"))

        return {
            "job_id": job_id,
            "job_title": job_title,
            "company": company,
            "salary": salary,
            "location": location,
            "experience": experience,
            "expiration_date": expiration_date,
            "job_url": job_url,
            "category_name": category["category_name"],
        }

    except Exception as e:
        print(f"Parse card error: {e}")
        return None

# DETAIL: LẤY THÔNG TIN THEO TITLE
async def get_detail_value(page, title):
    try:    
        items = page.locator("div.itemDetailInfo_center")
        count = await items.count()

        for i in range(count):
            item = items.nth(i)
            title_text = await get_text(item.locator(".titleContentSalary"))

            if (title_text.lower() == title.lower()):
                return await get_text(item.locator(".valContentSalary"))

    except Exception:
        pass

    return ""

# DETAIL: SECTION
async def get_detail_section(page, section_title):
    try:
        sections = page.locator("div.itemInfoSpecific")
        count = await sections.count()

        for i in range(count):
            section = sections.nth(i)

            title = await get_text(section.locator("h2.titleInfoSpecific"))

            if (title.lower() != section_title.lower()):
                continue

            content = await get_text(
                section.locator(".boxMainInfoSpecific"),
                multiline=True
            )

            return content

    except Exception:
        pass

    return ""

# DETAIL: JOB INFORMATION
async def get_job_information(page):
    result = {}
    try:
        items = page.locator("div.itemYauCauKhac")
        count = await items.count()

        for i in range(count):
            item = items.nth(i)
            title = await get_text(item.locator(".titleYauCauKhac"))
            value = await get_text(item.locator(".valYauCauKhac"))

            if not title:
                continue

            if title == "Bằng cấp":
                result["education"] = value

            elif title == "Cập nhật":
                result["posted_at"] = value

    except Exception:
        pass

    return result

# CRAWL DETAIL
async def crawl_job_detail(context, job_basic, crawled_at):
    job_url = job_basic["job_url"]

    page = await context.new_page()
    page.set_default_timeout(PAGE_TIMEOUT)
    success = False

    # RETRY
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            await page.goto(
                job_url,
                wait_until="domcontentloaded",
                timeout=PAGE_TIMEOUT
            )

            try:
                await page.locator("h1.titleNew"
                ).first.wait_for(
                    state="visible",
                    timeout=15000
                )

            except PlaywrightTimeoutError:
                print(f"[ERROR] Không thấy tiêu đề job {attempt}/{MAX_RETRIES}")
                continue
            
            # CHECK DETAIL
            if (await page.locator("h1.titleNew").count() == 0):
                print(f"[ERROR] Không thấy detail {attempt}/{MAX_RETRIES}")
                continue

            success = True
            break

        except PlaywrightTimeoutError:
            print(f"[ERROR] Timeout {attempt}/{MAX_RETRIES}")

        except Exception as e:
            print(f"[ERROR] Error {attempt}/{MAX_RETRIES}: {e}")

    # DETAIL FAILED
    if not success:
        await page.close()
        return None

    try:
        # TITLE
        job_title = await get_text(page.locator("h1.titleNew"))

        if not job_title:
            job_title = job_basic["job_title"]

        # SALARY
        salary = await get_detail_value(page,"Mức lương")

        if not salary:
            salary = job_basic["salary"]

        # LOCATION
        location = await get_detail_value(page, "Địa điểm")

        if not location:
            location = job_basic["location"]

        # expiration_date
        expiration_date = await get_detail_value(page, "Hạn nộp")

        if not expiration_date:
            expiration_date = job_basic["expiration_date"]

        # EXPERIENCE
        experience = await get_detail_value(page, "Kinh nghiệm")

        if not experience:
            experience = job_basic["experience"]

        # DESCRIPTION
        description = await get_detail_section(page, "Mô tả công việc")

        # REQUIREMENTS
        requirements = await get_detail_section(page, "Yêu cầu")

        # JOB INFORMATION
        job_information = (await get_job_information(page))

        # SKILLS
        skills = []

        # SUMMARY
        job = {
            "category_name": job_basic["category_name"],
            "job_id":job_basic["job_id"],
            "job_title": job_title,
            "company": job_basic["company"],
            "salary": salary,
            "location": location,
            "expiration_date": expiration_date,
            "posted_date": job_information.get("posted_at", ""),
            "job_url": job_url,
            "experience": experience,
            "education": job_information.get("education", ""),
            "skills": skills,
            "description": description,
            "requirements": requirements,
            "source_name": "timviec365",
            "crawled_at": crawled_at,
        }

        return job

    except Exception as e:
        print(f"Detail error {job_basic['job_id']}: {e}")
        return None

    finally:
        await page.close()

async def crawl_job_detail_task(context, job_basic, crawled_at, semaphore, index, total_jobs):
    async with semaphore:
        print(
            f"[DETAIL {index}/{total_jobs}] "
            f"{job_basic['job_title']}"
        )

        try:
            return await crawl_job_detail(
                context=context,
                job_basic=job_basic,
                crawled_at=crawled_at
            )
        
        except Exception as e:
            print(f"[DETAIL ERROR] {job_basic['job_id']}: {e}")
            return None

# CRAWL ONE CATEGORY PAGE
async def crawl_category_page(page, category, page_number):
    page_url = build_page_url(category, page_number)
    success = False

    for attempt in range(1, MAX_RETRIES + 1):
        try:
            await page.goto(
                page_url,
                wait_until="domcontentloaded",
                timeout=PAGE_TIMEOUT
            )

            # CHỜ JOB CARD
            await page.locator(
                "div.item_vl[data-newid]"
            ).first.wait_for(
                state="attached",
                timeout=30000
            )

            success = True
            break

        except PlaywrightTimeoutError:
            print(f"Timeout listing {attempt}/{MAX_RETRIES}")

        except Exception as e:
            print(f"Listing error {attempt}/{MAX_RETRIES}: {e}")

    if not success:
        return 0, 0, []

    # GET CARDS
    cards, card_count = (await get_job_cards(page))

    if card_count == 0:
        print("Không có job trên trang.")
        return 0, 0, []

    # PARSE
    jobs = []

    for i in range(card_count):
        card = cards.nth(i)
        
        job = await parse_job_card(card, category)
        if not job:
            continue

        job_id = job["job_id"]
        if not job_id:
            continue

        jobs.append(job)

    return (card_count, len(jobs), jobs)

async def main():
    # TIMESTAMP
    crawled_at = (
        datetime.now()
        .astimezone()
        .isoformat()
    )

    # PLAYWRIGHT
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(
            locale="vi-VN",
            viewport={"width": 1920, "height": 1080},

            user_agent=(
                "Mozilla/5.0 "
                "(Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 "
                "(KHTML, like Gecko) "
                "Chrome/150.0.0.0 "
                "Safari/537.36"
            )
        )

        context.set_default_timeout(PAGE_TIMEOUT)
        listing_page = (await context.new_page())

        sink = await asyncio.to_thread(BronzeSink, 'timviec365')
        semaphore = asyncio.Semaphore(CONCURRENCY)
        collected = 0
        category_statistics = {}

        # CRAWL CATEGORY
        for category in CATEGORIES:
            category_name = (category["category_name"])
            print(category_name)

            first_page_url = build_page_url(category, 1)
            success = False

            for attempt in range(1, MAX_RETRIES + 1):
                try:
                    await listing_page.goto(
                        first_page_url,
                        wait_until="domcontentloaded",
                        timeout=PAGE_TIMEOUT
                    )

                    await listing_page.locator("div.item_vl[data-newid]"
                    ).first.wait_for(
                        state="attached",
                        timeout=30000
                    )

                    success = True
                    break

                except PlaywrightTimeoutError:
                    print(f"Timeout page 1 {attempt}/{MAX_RETRIES}")

                except Exception as e:
                    print(f"Error page 1 {attempt}/{MAX_RETRIES}: {e}")

            if not success:
                print(f"[ERROR] Không mở được category '{category_name}'")

                category_statistics[category_name] = {
                    "last_page": 0,
                    "pages_crawled": 0,
                    "jobs": 0
                }

                continue

            last_page = await get_last_page(listing_page)

            # CRAWL PAGE 1 to LAST PAGE
            category_jobs = 0
            pages_crawled = 0

            for page_number in range(1, last_page + 1):
                (
                    card_count,
                    job_count,
                    page_jobs
                ) = await crawl_category_page(
                    listing_page,
                    category,
                    page_number
                )

                # PAGE EMPTY
                if job_count == 0:
                    print(f"[ERROR] Page {page_number} không có job.")
                    continue

                pages_crawled += 1
                new_jobs = 0

                tasks = [asyncio.create_task(crawl_job_detail_task(context=context, job_basic=job,
                    crawled_at=crawled_at, semaphore=semaphore, index=i,
                    total_jobs=len(page_jobs))) for i,job in enumerate(page_jobs,1)]
                try:
                    for task in asyncio.as_completed(tasks):
                        try:
                            result = await task
                        except Exception as exc:
                            print(f"[TASK ERROR] {exc}")
                            continue
                        if result:
                            await asyncio.to_thread(sink.add, result)
                            new_jobs += 1
                            category_jobs += 1
                            collected += 1
                    await asyncio.to_thread(sink.flush)
                finally:
                    for task in tasks:
                        if not task.done():
                            task.cancel()
                    await asyncio.gather(*tasks, return_exceptions=True)
                print(f"Page {page_number}: {new_jobs} observations")

        await asyncio.to_thread(sink.flush)
        print(f"Total observations: {collected}")

        # FINAL
        print(f"{len(CATEGORIES)} danh mục")
        print(f"Output: s3://{sink.bucket}/{sink.prefix}")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())