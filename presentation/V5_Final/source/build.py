from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE,MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN,MSO_ANCHOR,MSO_AUTO_SIZE
from pptx.enum.chart import XL_CHART_TYPE,XL_LABEL_POSITION,XL_TICK_LABEL_POSITION,XL_LEGEND_POSITION
from pptx.chart.data import CategoryChartData
from PIL import Image,ImageFont
from pathlib import Path
import zipfile,io
base=Path(__file__).parent
import json
out=base.parent
root=out.parents[1]
rows=json.loads((base/'slides.json').read_text(encoding='utf-8-sig'))
bc=zipfile.ZipFile(root/'Bao_Cao_Do_An_Hoan_Thien.docx')
P=Presentation()
P.core_properties.title=rows[0]['title']
P.core_properties.author='Trần Thảo Tiến, Nguyễn Thị Ngọc Trinh, Quan Gia Mẫn'
P.core_properties.subject='Data Lakehouse · Bảo vệ đề tài'
def stamp(sec): return f'{sec//60:02d}:{sec%60:02d}'
timer=0
notes=['# Kịch bản bảo vệ · 15 phút','Thời lượng dự kiến gồm demo ngắn với bốn màn hình mở sẵn. Hỏi đáp tính riêng.']
for i,r in enumerate(rows,1):
 notes.extend([f"## {i:02d} · {r['title']}",f"**{stamp(timer)} – {stamp(timer+r['time'])}** · {r['time']} giây",r['note']])
 timer+=r['time']
assert len(rows)==25 and timer==900
(out/'Speaker_Notes.md').write_text('\n\n'.join(notes)+'\n',encoding='utf8')
sections=['TỔNG QUAN ĐỀ TÀI','CƠ SỞ LÝ THUYẾT','THIẾT KẾ VÀ XÂY DỰNG','THỰC NGHIỆM VÀ ĐÁNH GIÁ','PHÂN TÍCH THỊ TRƯỜNG','DEMO VÀ KẾT LUẬN']
def U(x):return Pt(x*.75)
P.slide_width=U(1280);P.slide_height=U(720)
N='071426';W='FFFFFF';I='10243D';B='3478F6';G='14B8A6';C='22D3EE';M='14B8A6';L='64748B';A='C4D6E8';D='CED9E6';Y='FFD485';paper='F5F7FA'
rgb=RGBColor.from_string
def paint(o,c):
 o.shadow.inherit=False;o.fill.solid();o.fill.fore_color.rgb=rgb(c);o.line.fill.background()
def t(x,y,w,txt,size=25,c=None,b=False,al='l',h=None):
 txt=str(txt)
 font=ImageFont.truetype('C:/Windows/Fonts/segoeui'+('b' if b else '')+'.ttf',100)
 width=max(font.getlength(j) for j in txt.split('\n'))/100
 size=min(size,(w-3)/max(width,1))
 if size<16: print('small',num,txt[:40],size)
 ht=h or size*1.28*len(txt.split('\n'))
 sh=s.shapes.add_textbox(U(x),U(y),U(w),U(ht));sh.name=txt[:48]
 tf=sh.text_frame;tf.word_wrap=False;tf.auto_size=MSO_AUTO_SIZE.NONE;tf.vertical_anchor=MSO_ANCHOR.MIDDLE
 tf.margin_top=tf.margin_bottom=tf.margin_left=tf.margin_right=0
 for i,line in enumerate(txt.split('\n')):
  p=tf.add_paragraph() if i else tf.paragraphs[0];p.space_before=p.space_after=Pt(0);p.line_spacing=U(size*1.25)
  p.alignment={'l':PP_ALIGN.LEFT,'c':PP_ALIGN.CENTER,'r':PP_ALIGN.RIGHT}[al]
  r=p.add_run();r.text=line;r.font.name='Segoe UI';r.font.size=U(size);r.font.bold=b;r.font.italic=False;r.font.color.rgb=rgb(c or fg)
 return sh
def rect(x,y,w,h,c):
 sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,U(x),U(y),U(w),U(h));paint(sh,c)
def line(x,y,x2,y2,c=None,k=2):
 l=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,U(x),U(y),U(x2),U(y2));l.shadow.inherit=False;l.line.width=U(k);l.line.color.rgb=rgb(c or rule)
def arrow(x,y,x2,c=None):
 c=c or hi;line(x,y,x2-9,y,c,3);a=s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,U(x2-14),U(y-7),U(14),U(14));a.rotation=90;paint(a,c)
def img(n,box,x,y,w):
 im=Image.open(io.BytesIO(bc.read('word/media/image%d.png'%n))).crop(box);buf=io.BytesIO();im.save(buf,'PNG');buf.seek(0);s.shapes.add_picture(buf,U(x),U(y),U(w))
def start(i):
 global s,num,fg,sub,hi,green,rule,dark
 num=i;dark=i in (1,6,9,13,18,23,25)
 fg,sub,hi,green,rule=(W,A,C,M,'385067') if dark else (I,L,B,G,D)
 s=P.slides.add_slide(P.slide_layouts[6]);f=s.background.fill;f.solid();f.fore_color.rgb=rgb(N if dark else paper)
 r=rows[i-1];title,src,note=r['title'],r['src'],r['note']
 section=sum(i>k for k in [4,8,15,17,22]);tag=f'{section+1:02d}   /   '+sections[section]
 s.notes_slide.notes_text_frame.text=note
 if i not in (1,25):
  rect(64,39,28,9,hi);t(104,30,970,tag,18,fg,True);t(1120,34,96,'%02d / 25'%i,18,sub,True,'r')
  t(62,76,1156,title,44,fg,True)
  line(64,656,1216,656,rule,1.4);t(64,666,1152,src,17,sub)
def plane(cx,cy,w,h,clr):
 pts=[(cx,cy-h),(cx+w,cy),(cx,cy+h),(cx-w,cy)]
 for points,c in [(pts,clr[0]),([pts[3],pts[2],(cx,cy+h+18),(cx-w,cy+18)],clr[1]),([pts[1],pts[2],(cx,cy+h+18),(cx+w,cy+18)],clr[2])]:
  fb=s.shapes.build_freeform(*points[0],scale=U(1));fb.add_line_segments(points[1:],close=True);paint(fb.convert_to_shape(),c)
def dot(x,y,r,c):
 o=s.shapes.add_shape(MSO_SHAPE.OVAL,U(x-r),U(y-r),U(2*r),U(2*r));paint(o,c)
def polygon(pts,c):
 p=s.shapes.build_freeform(*pts[0],scale=U(1));p.add_line_segments(pts[1:],close=True);paint(p.convert_to_shape(),c)
def column(x,y,height):
 w=20;h=9
 polygon([(x-w,y),(x,y+h),(x,y+h-height),(x-w,y-height)],'0A548F')
 polygon([(x+w,y),(x,y+h),(x,y+h-height),(x+w,y-height)],'193865')
 polygon([(x-w,y-height),(x,y-h-height),(x+w,y-height),(x,y+h-height)],W)
def hero():
 # Editable isometric illustration. The skyline is conceptual.
 for y,colors in [(526,(B,'1756B8','103775')),(441,(C,'138EAE','126589')),(356,(G,'0B807E','07505E'))]:
  plane(974,y,237,97,colors)
  for k in range(5):dot(1179-14*k,y+22+6*k,2.5,W)
 for k in range(-3,4):
  x=974+k*59
  for sign in (-1,1):
   line(x,356+sign*(97-abs(k)*24),974+sign*0,356+sign*97,'4BCEBF',1)
 for x,y,h in [(889,335,63),(938,314,112),(987,293,88),(1036,314,147),(1085,335,93),(1134,356,55)]:
  column(x,y,h)
 for x,y in [(859,374),(918,396),(977,418)]:
  dot(x,y-39,10,N);dot(x,y-14,16,N);rect(x-16,y-14,32,13,N)
 for i,(x,y) in enumerate([(1004,376),(1050,392),(1103,377)]):
  if i:line(px,py,x,y,W,4)
  dot(x,y,7,W);px=x;py=y
def table(x,y,widths,data,dy=70,colors={},sz=25):
 for i,r in enumerate(data):
  line(x,y+i*dy,x+sum(widths),y+i*dy,rule,1.5);xx=x
  for j,(entry,w) in enumerate(zip(r,widths)):
   c=colors.get((i,j));t(xx+3,y+i*dy,w-10,entry,sz if i else 20,c or (fg if i else sub),bool(c) or i==0,'l' if j==0 else 'r',dy);xx+=w
 line(x,y+dy*len(data),x+sum(widths),y+dy*len(data),rule,1.5)
def chart(x,y,w,h,cats,series,mx,fmt='0'):
 d=CategoryChartData();d.categories=cats[::-1]
 for name,values,col in series[::-1]:d.add_series(name,values[::-1],number_format=fmt)
 ch=s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED,U(x),U(y),U(w),U(h),d).chart
 ch.has_legend=False;ch.has_title=False
 ax=ch.value_axis;ax.minimum_scale=0;ax.maximum_scale=mx;ax.visible=True;ax.tick_label_position=XL_TICK_LABEL_POSITION.NONE;ax.format.line.fill.background();ax.has_major_gridlines=False
 ca=ch.category_axis;ca.tick_labels.font.name='Segoe UI';ca.tick_labels.font.size=Pt(16);ca.tick_labels.font.color.rgb=rgb(fg);ca.format.line.fill.background()
 pl=ch.plots[0];pl.gap_width=65;pl.has_data_labels=True
 dl=pl.data_labels;dl.position=XL_LABEL_POSITION.OUTSIDE_END;dl.number_format=fmt;dl.font.name='Segoe UI';dl.font.size=Pt(16);dl.font.bold=True;dl.font.color.rgb=rgb(fg)
 for a,(_,_,col) in zip(ch.series,series[::-1]):a.format.fill.solid();a.format.fill.fore_color.rgb=rgb(col)


# Slide 1
start(1)
hero()
t(64,44,1120,'TRƯỜNG ĐẠI HỌC CÔNG NGHỆ KỸ THUẬT TP. HỒ CHÍ MINH',21,W,True)
t(64,83,680,'KHOA CÔNG NGHỆ THÔNG TIN',18,C,True)
t(63,177,660,'Xây dựng',39,A)
t(58,220,655,'Data Lakehouse',78,W,True)
t(64,337,681,'Phân tích nguồn nhân lực và thị trường\nlao động tại Việt Nam',33,W,True)
line(64,470,680,470,'325373')
t(64,497,284,'Trần Thảo Tiến\nNguyễn Thị Ngọc Trinh\nQuan Gia Mẫn',22,W,True)
t(353,497,147,'23133076\n23133079\n23133042',22,A)
t(64,625,688,'GVHD    ThS. Trần Trọng Bình',24,C,True)

# Slide 2
start(2)
t(64,180,440,'Từ tệp nguồn',46,I,True)
t(64,247,459,'đến kết quả\ncó thể kiểm tra',47,B,True)
t(65,479,425,'Một câu hỏi xuyên suốt',22,L)
t(65,528,480,'Mỗi chỉ số được tính từ\nnhững bản ghi nào?',30,I,True)
for i,name in enumerate(['Tổng quan đề tài','Cơ sở lý thuyết','Thiết kế và xây dựng hệ thống','Thực nghiệm và đánh giá','Phân tích thị trường lao động','Demo và kết luận']):
 y=166+i*76;line(589,y,1216,y);t(590,y,78,f'{i+1:02d}',22,B,True,'l',75)
 t(676,y,540,name,27,I,True,'l',75)

# Slide 3
start(3)
for i,(a,b,c) in enumerate([('Tin tuyển dụng','Văn bản thay đổi theo đợt đăng','Ngày đăng khác ngày thu thập'),('Tuyển sinh','Hồ sơ do từng trường công bố','Nhiều chương trình chung chỉ tiêu'),('Thống kê lao động','Bảng rộng theo năm và địa phương','Đơn vị và cách tổng hợp khác nhau')]):
 y=190+126*i;line(64,y,594,y);t(64,y+14,590,a,28,I,True);t(64,y+62,590,b,23,L)
 line(628,y+50,717,365,B,2);dot(628,y+50,6,B)
dot(717,365,8,G)
t(766,207,446,'Ghép thủ công',34,I,True)
t(767,285,449,'Dễ trộn kỳ quan sát,\nđếm lặp và bỏ sót dữ liệu\nkhi nguồn thay đổi.',26,I)
t(768,464,451,'Cần một kho chung giữ\nđược dấu vết từng nguồn.',27,B,True)

# Slide 4
start(4)
t(64,172,1152,'Tích hợp dữ liệu Việt Nam theo lô, từ nguồn gốc đến sản phẩm phân tích.',30,I,True)
for i,(a,b,c) in enumerate([('Tích hợp','Thu thập và chuẩn hóa','Kho dữ liệu ba tầng'),('Khai thác văn bản','Nhận diện kỹ năng bằng NLP','Bảng liên kết tin và kỹ năng'),('Phân tích','Mô hình hóa và truy vấn','Dashboard và thử nghiệm dự báo')]):
 x=64+i*389;line(x,270,x+358,270,[B,G,I][i],5);t(x,302,358,a,30,I,True);t(x,369,360,b,22,L);t(x,432,359,c,22,I,True)
rect(64,533,1152,82,I);t(85,533,1110,'Phạm vi khảo sát     /     Hai nguồn tin đăng, 21 trường và thống kê kinh tế – lao động',23,W,True,'l',82)

# Slide 5
start(5)
for i,(name,b,desc,col) in enumerate([('Data Warehouse','Bảng theo lược đồ','Tổ chức dữ liệu đã chuẩn hóa\nđể truy vấn và báo cáo.',I),('Data Lake','Tệp nhiều định dạng','Lưu tệp gốc, từ văn bản\nđến bảng dữ liệu.',I),('Data Lakehouse','Quản lý bảng trên kho tệp','Giữ dữ liệu nguồn và quản lý\nphiên bản bảng phân tích.',B)]):
 x=64+390*i
 if i==0:
  for k in range(3):
   for j in range(4):rect(x+j*48,195+k*28,43,23,[B,I,G][k])
 elif i==1:
  for k in range(3):
   rect(x+56*k,187+k*7,48,67,[B,I,G][k])
   for j in range(3):line(x+56*k+9,203+k*7+12*j,x+56*k+38,203+k*7+12*j,W,2)
 else:
  for k in range(3):plane(x+109,262-k*33,92,29,[(B,I,I),(C,'137290','0C6080'),(G,'0E8478','0E655E')][k])
 t(x,325,374,name,32,col,True);t(x,390,365,b,24,I,True);t(x,444,365,desc,23,L)
t(64,578,1152,'Lựa chọn của nhóm    /    MinIO giữ tệp, Delta Lake quản lý bảng, Trino đọc bằng SQL.',24,I,True)

# Slide 6
start(6)
for i,(name,txt,c,cols) in enumerate([('Bronze','Tệp nguồn → chuỗi lương gốc và mã lô.',C,('D49A70','AC663B','875135')),('Silver','Chuỗi lương → hai cận và trung điểm hợp lệ.',W,('CEDCE9','8EA5BB','677E95')),('Gold','Trung điểm từng tin → trung vị khi truy vấn.',M,('FFD485','CD9934','A77C26'))]):
 y=490-i*133;plane(286,y,201,68,cols);t(134,y-11,304,name.upper(),24,N,True,'c')
 t(560,y-45,630,name,30,c,True);t(560,y+3,660,txt,24,W)
t(64,594,1152,'Lương thỏa thuận được giữ ở trạng thái chưa xác định, không thay bằng 0.',23,A)

# Slide 7
start(7)
for i,(topic,a,b) in enumerate([('Thu thập và xử lý','Python · Apache Spark','Python thu thập và xử lý văn bản. Spark biến đổi bảng.'),('Lưu trữ','MinIO · Delta Lake','Lưu đối tượng và quản lý phiên bản bảng Delta.'),('Điều phối','Apache Airflow','Quản lý thứ tự, trạng thái và nhật ký tác vụ.'),('Siêu dữ liệu','Hive Metastore · PostgreSQL','Metastore lưu thông tin bảng trong PostgreSQL.'),('Khai thác','Trino · Apache Superset','Trino thực thi SQL, Superset trình bày kết quả.'),('Triển khai','Docker Compose','Cấu hình dịch vụ và mạng dùng chung trên máy cục bộ.')]):
 y=163+i*77;line(64,y,1216,y);t(64,y,258,topic,22,L,True,'l',73);t(332,y,362,a,24,I,True,'l',73);t(712,y,501,b,21,I,False,'l',73)

# Slide 8
start(8)
t(64,160,1152,'NLP xử lý ngôn ngữ tự nhiên. NER xác định vị trí và loại thực thể trong văn bản.',24,L)
t(64,232,1152,'Ví dụ minh họa    /    “Biết Python và làm việc nhóm.”',29,I,True)
for i,(token,lab,col) in enumerate([('Biết','O',L),('Python','B · cứng',B),('và','O',L),('làm','B · mềm',G),('việc','I · mềm',G),('nhóm','I · mềm',G)]):
 x=64+193*i;line(x,373,x+174,373,col,5);t(x,310,174,token,31,I,True,'c');t(x,387,174,lab,23,I,True,'c')
t(64,472,560,'Transformer   /   XLM-RoBERTa',27,I,True)
t(64,523,555,'Dùng ngữ cảnh để gán nhãn bắt đầu (B),\ntiếp nối (I) hoặc ngoài thực thể (O).',23,L)
t(668,472,548,'Độ tương đồng cosin',27,I,True)
t(668,523,548,'So hướng của hai vector tên kỹ năng\nđể tìm tên gần nghĩa trong cùng loại.',23,L)

# Slide 9
start(9)
t(64,168,1152,'ĐIỀU PHỐI    /    Airflow quản lý tác vụ nạp, xử lý và kiểm tra',23,C,True)
for i,(n,subt) in enumerate([('Nguồn','Web, CSV'),('Thu thập','Python'),('Bronze','Tệp, bảng'),('Silver','Làm sạch'),('Gold','Fact, chiều'),('Trino','SQL'),('Superset','Biểu đồ')]):
 x=64+167*i;rect(x,250,143,102,('103650' if i in (2,3,4) else I))
 t(x+3,260,137,n,25,[W,W,C,C,C,W,W][i],True,'c');t(x+3,310,137,subt,19,A,False,'c')
 if i<6:arrow(x+144,303,x+165,C)
line(398,380,875,380,M,3);line(398,365,398,380,M,3);line(875,365,875,380,M,3)
t(274,396,735,'MinIO   /   Bảng Delta và tệp Parquet',24,W,True,'c')
t(274,435,735,'Python và Spark đọc, biến đổi và ghi dữ liệu',22,A,False,'c')
line(64,505,1216,505);t(64,535,217,'SIÊU DỮ LIỆU',20,M,True)
for i,n in enumerate(['Trino','Hive Metastore','PostgreSQL']):
 x=295+i*314;t(x,525,260,n,26,W,True,'c')
 if i<2:arrow(x+254,546,x+316,M)
t(64,599,1152,'Hàng trên biểu diễn chiều dữ liệu. Yêu cầu SQL đi từ Superset đến Trino.',21,A)

# Slide 10
start(10)
for i,(title,label,yr,val,color) in enumerate([('Tuyển dụng','Thu thập web từ CareerViet và Timviec365','Thu thập năm 2026','17.508 mã tin',B),('Tuyển sinh','Tổng hợp hồ sơ trường thành CSV','2019 – 2026','21 trường',I),('Kinh tế và lao động','Tải bảng PX-Web của Cục Thống kê','2015 – 2025','48 chỉ tiêu',I)]):
 y=178+135*i;line(64,y,1216,y);t(64,y+20,450,title,31,fg,True);t(64,y+72,450,label,22,sub);t(515,y+40,310,yr,25);t(837,y+29,379,val,40,color,True,'r')
t(64,597,1150,'957 tin có năm đăng 2025 được thu thập trong năm 2026.',24,B,True)

# Slide 11
start(11)
img(15,(0,0,459,275),64,172,604)
t(64,539,660,'MinIO  /  Vùng lưu trữ Bronze',19,L)
for i,(a,b) in enumerate([('Tin tuyển dụng','Website → Parquet → Bronze.\nFile Tracker theo dõi tệp đã xử lý.'),('Tuyển sinh và thống kê','CSV → Spark → bảng Delta.')]):
 y=194+184*i;t(753,y,462,a,29,B if not i else I,True);t(753,y+61,463,b,24)
t(64,589,1150,'Tệp mới vẫn có thể chứa tin đã có trong snapshot Silver.',30,I,True)

# Slide 12
start(12)
t(64,168,1152,'Tin đăng   /   Làm sạch → chuẩn hóa → đối sánh → hợp nhất với snapshot trước',25,I,True)
for i,(lab,b,c) in enumerate([('Tuyển dụng','19.596 quan sát → 17.430 tin','Chuẩn hóa ngày, địa điểm và lương. Giữ trạng thái thiếu.'),('Thống kê','805 dòng → 8.976 quan sát','Tách cột năm thành dòng, gắn mã chỉ tiêu và đơn vị.'),('Tuyển sinh','12 dòng → 1 nhóm dùng chung','Nhận diện nhóm dùng chung để Gold chỉ cộng 150 chỉ tiêu một lần.')]):
 y=247+114*i;line(64,y,1216,y);t(64,y,222,lab,24,L,True,'l',108);t(295,y,384,b,25,I,True,'l',108)
 parts=c.replace('lương. ','lương.\n').replace('dòng, ','dòng,\n').replace('chung để','chung\nđể')
 t(715,y,497,parts,23,I,False,'l',108)
t(64,604,1152,'Quy tắc loại trùng xét nguồn, mã tin và nội dung khi thiếu mã tuyển dụng.',22,I,True)

# Slide 13
start(13)
for i,(a1,b) in enumerate([('Tách token','Mô tả và yêu cầu\nCửa sổ 512 token\nChồng 64 token'),('Nhận diện','XLM-RoBERTa Large\nGán nhãn BIO\nKhôi phục vị trí ký tự'),('Chuẩn hóa','So tên cùng loại\nbằng vector SBERT\nChọn tên đại diện'),('Tạo liên kết','Ghép mã tin và mã\nkỹ năng, sau đó\nloại cặp trùng')]):
 x=64+i*294;t(x,190,220,'0'+str(i+1),25,C,True)
 if i<3:arrow(x+62,209,x+262,C)
 t(x,254,281,a1,29,W,True);t(x,323,280,b,23,A)
line(64,460,1216,460)
t(64,489,1152,'Ví dụ    /    “Biết Python”   →   Python   →   HARD_SKILL   →   một cặp tin–kỹ năng',25,W,True)
t(64,563,1152,'NER học hai loại gồm chuyên môn và kỹ năng mềm. Gold còn lưu loại ngoại ngữ.',22,C)

# Slide 14
start(14)
t(64,160,1152,'Fact Constellation   /   Quan hệ khóa rút gọn ở nhánh tin đăng',23,L)
def node(x,y,w,lab,desc,col):
 rect(x,y,w,91,col if col!=G else I);t(x+12,y+8,w-24,lab,23,W,True,'c');t(x+12,y+47,w-24,desc,19,W,False,'c')
for yy in [270,388]:
 line(365,329,430,329,B,3);line(430,329,430,yy,B,3);line(430,yy,510,yy,B,3);line(835,yy,953,yy,G,3)
node(64,283,301,'fact_job_posting','1 dòng / tin',N)
node(510,224,325,'fact_job_skill','1 cặp tin và kỹ năng',B)
node(510,342,325,'bridge_job_location','1 cặp tin và địa điểm',B)
node(953,224,263,'dim_skill','skill_key',G);node(953,342,263,'dim_location','location_key',G)
t(330,226,171,'job_fact_key',19,B,True,'c');t(64,484,1152,'Chiều dùng chung   /   dim_date và dim_location',24,B,True)
t(64,535,1140,'fact_admission    /    Một hồ sơ tuyển sinh theo admission_id → trường, ngành, chương trình',23,I,True)
t(64,584,1152,'fact_economic_statistics    /    Một tổ hợp ngày, địa phương, ngành, nghề và chỉ tiêu',23,I,True)

# Slide 15
start(15)
t(64,174,633,'Silver   /   Hai tác vụ đầu của DAG xử lý dữ liệu',25,B,True)
img(32,(23,61,409,151),64,238,605)
t(64,399,641,'Kiểm tra thống kê bằng Spark   /   Trích nhật ký Silver',21,L,True)
img(35,(795,550,1065,609),64,450,501)
line(717,183,717,562)
t(760,174,455,'Gold   /   build_fact_job_posting',25,I,True)
for i,(lab,cap) in enumerate([('Đọc con trỏ snapshot','Kiểm tra lại trước từng bước.'),('Xây dựng và kiểm tra','Tin, kỹ năng, địa điểm và nghề.'),('Xác nhận phiên bản','Dừng nếu Silver đã thay đổi.')]):
 y=243+111*i;t(760,y,450,lab,26,I,True);t(760,y+43,455,cap,22,L)
t(64,587,1152,'Docker Compose · 8 dịch vụ đang chạy. Lịch tự động toàn chuỗi chưa được xác nhận.',23,I,True)

# Slide 16
start(16)
for i,(num,txt,co) in enumerate([('19.596','quan sát tích lũy',I),('17.430','tin Silver',B),('17.508','tin Gold',I)]):
 x=64+i*430;t(x,180,212,num,59,co,True);t(x,270,286,txt,23,L)
 if i<2:
  arrow(x+235,233,x+390,B);t(x+215,173,188,['−2.166 trùng','+78 lịch sử'][i],22,I,True,'c')
line(64,349,1216,349)
t(64,380,556,'137.143 cặp tin–kỹ năng',31,I,True)
t(64,445,551,'Số cặp phân biệt bằng số dòng.\nKhông thiếu khóa tin, kỹ năng,\nngày hoặc địa phương khi đối chiếu.',23,L)
t(680,380,536,'Khóa hợp lệ vẫn có thể thiếu dữ liệu',28,I,True)
t(680,445,534,'1.792 tin thiếu địa phương chính.\n682 tin thiếu ngày đăng.\nMẫu hợp lệ tùy theo câu hỏi.',23,L)
t(64,594,1152,'MERGE theo mã tin giữ thêm lịch sử ở Gold so với snapshot Silver.',23,I,True)

# Slide 17
start(17)
t(64,160,1140,'500 văn bản huấn luyện   /   84 văn bản xác thực   /   825 thực thể chuẩn',24,L)
t(60,231,502,'68,56%',86,I,True)
t(64,358,500,'F1 toàn tập xác thực',27,I,True)
t(64,432,528,'Precision   59,71%      Recall   80,48%',24,B,True)
t(595,244,610,'F1 theo loại kỹ năng',26,I,True)
chart(573,306,628,182,['Kỹ năng mềm','Chuyên môn'],[('F1',[.7953,.6466],B)],1.0,'0.00%')
line(64,517,1216,517);t(64,547,1152,'376/448 dự đoán dư thuộc nhóm chuyên môn. Cần kiểm tra lại ranh giới cụm từ.',24,I,True)
t(64,596,1152,'Chưa có điểm kiểm thử độc lập. Độ phủ tin có kỹ năng là một chỉ số riêng.',21,L)

# Slide 18
start(18)
im=Image.open(base/'superset72.png')
def screenshot(box,x,y,w):
 buf=io.BytesIO();im.crop(box).save(buf,'PNG');buf.seek(0)
 s.shapes.add_picture(buf,U(x),U(y),U(w))
screenshot((417,352,2350,657),64,171,1152)
t(64,373,1152,'Ảnh thật từ gói V7.2 mở trên Superset tạm   /   Toàn kỳ, không lọc',20,A)
t(64,429,562,'4.117 định danh nhà tuyển dụng',26,C,True)
t(64,479,547,'Tạo theo nguồn và tên chuẩn hóa.\nMột đơn vị có thể có nhiều mã.',22,W)
t(667,429,548,'9.498 tin có trung điểm lương',26,C,True)
t(667,479,550,'Trung vị xấp xỉ 16,93 triệu đồng.\nChưa thống nhất kỳ trả lương.',22,W)
t(64,588,1152,'Kinh tế   /   Tuyển dụng   /   Đào tạo   /   Đối chiếu   /   Kỹ năng   /   Dự báo và định hướng',22,A,True)

# Slide 19
start(19)
t(64,162,1150,'Tỷ trọng lao động cả nước   /   Hai ngành, hai mốc năm',24,L)
x1,x2=353,810
for x,label in [(x1,'2015'),(x2,'2025')]:
 t(x-59,208,118,label,23,I,True,'c');line(x,282,x,563,D,2)
for i,(label,l,r,col) in enumerate([('Nông nghiệp, lâm nghiệp\nvà thủy sản',43.60,25.76,B),('Công nghiệp\nchế biến, chế tạo',15.90,23.85,G)]):
 y1=285+(44-l)*9;y2=285+(44-r)*9
 line(x1,y1,x2,y2,col,6);dot(x1,y1,9,col);dot(x2,y2,9,col)
 t(64,y1-38,238,label,21,I,True,'r')
 t(x1+32,y1-37 if not i else y1+7,143,('%.2f'%l).replace('.',',')+'%',24,I,True)
 t(x2+20,y2-39 if not i else y2+3,136,('%.2f'%r).replace('.',',')+'%',24,I,True)
t(980,270,229,'27,70',43,L,True)
t(980,341,224,'giảm còn',23,L)
t(980,383,229,'1,91',56,I,True)
t(980,473,225,'điểm phần trăm',22,I,True)
t(64,591,1152,'Chế biến, chế tạo tăng tỷ trọng và tiến gần nhóm nông, lâm nghiệp và thủy sản.',24,I,True)

# Slide 20
start(20)
t(64,167,486,'Số tin toàn kỳ theo địa phương',26,I,True)
chart(52,248,484,235,['TP.HCM','Hà Nội','Bình Dương','Đồng Nai'],[('Tin',[5996,4416,664,657],B)],8100)
t(64,506,493,'TP.HCM và Hà Nội chiếm 59,47%\ntrong 17.508 tin thu thập.',23,I,True)
t(574,167,643,'Lương đăng tuyển và thu nhập năm 2025',26,I,True)
table(574,236,[243,179,220],[['Địa phương','Lương¹','Thu nhập²'],['Hà Nội','17,67','12,13'],['TP.HCM','15,00','10,68'],['Bình Dương','15,00','10,24'],['Bắc Ninh','15,00','9,59']],47,{(2,1):B,(3,1):B,(4,1):B},22)
t(575,491,645,'¹ Trung vị, triệu đồng.   ² Bình quân, triệu đồng/tháng.\nTrích 4/5 địa phương có từ 10 quan sát lương và ghép được.',20,L)
t(64,597,1152,'Ba nơi cùng trung vị 15 triệu đồng có thu nhập khác nhau. Kỳ trả trên tin chưa đồng nhất.',22,I,True)

# Slide 21
start(21)
t(64,170,640,'5 kỹ năng dẫn đầu   /   Số tin phân biệt',26,I,True)
chart(52,244,638,277,['Giao tiếp','Excel','Tiếng Anh','Bán hàng','Làm việc nhóm'],[('Tin',[7426,4072,3668,3035,2808],B)],9500)
t(735,170,480,'137.143 liên kết toàn kỳ',26,I,True)
t(735,227,480,'3.841 mã kỹ năng trong 17.204 tin',21,L)
rect(735,298,469*99004/137143,42,B);rect(735+469*99004/137143,298,469*38137/137143,42,G)
for i,(tt,n,c) in enumerate([('Chuyên môn','72,19%',B),('Kỹ năng mềm','27,81%',G),('Ngoại ngữ','2 liên kết',L)]):
 y=366+i*49;rect(735,y+7,15,15,c);t(771,y,265,tt,21,I);t(1024,y,181,n,22,I,True,'r')
t(64,560,1152,'Có thể dùng danh sách để rà soát nội dung đào tạo theo nghề.',26,I,True)
t(64,605,1152,'Một kỹ năng được đề cập chưa chắc là bắt buộc. Hai liên kết ngoại ngữ quá nhỏ để hiện trên thanh.',20,L)

# Slide 22
start(22)
t(64,166,1152,'Ba phép đo riêng   /   Chỉ tiêu tuyển sinh, tỷ trọng theo ngành và dự báo số tin',23,L)
for x,txt in [(64,'Chỉ tiêu của 21 trường'),(453,'Cơ cấu năm 2025'),(846,'Dự báo tin đăng')]:
 line(x,232,x+355,232,B,4);t(x,255,361,txt,26,I,True)
d=CategoryChartData();d.categories=['2019','','','2022','','','','2026'];d.add_series('Chỉ tiêu',[74822,76744,82142,83543,83564,91470,93165,101808])
ch=s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS,U(54),U(314),U(360),U(132),d).chart
ch.has_legend=False;ch.has_title=False
ax=ch.value_axis;ax.minimum_scale=70000;ax.maximum_scale=110000;ax.tick_label_position=XL_TICK_LABEL_POSITION.NONE;ax.has_major_gridlines=False
ch.category_axis.tick_labels.font.size=Pt(13);ch.series[0].format.line.color.rgb=rgb(B);ch.series[0].format.line.width=Pt(3)
t(64,459,360,'74.822 → 101.808',30,I,True)
t(64,512,360,'2019–2026   ·   tăng 36,07%',21,L)
t(453,315,367,'Kỹ thuật và công nghệ',22,I,True)
t(453,363,367,'56,31% tin   ·   34,13% chỉ tiêu',22,I)
t(453,418,365,'+22,18 điểm phần trăm',37,B,True)
t(453,492,367,'8 nhóm chung   /   785 tin\nvà 92.925 chỉ tiêu trực tiếp',21,L)
t(846,313,373,'Kỹ thuật và công nghệ',22,I,True)
for i,(cap,nn,ww) in enumerate([('12/2025', '21',171),('01/2026','22,33',182)]):
 y=349+i*42;t(846,y,87,cap,19,I,True);rect(939,y+4,ww,20,[I,G][i]);t(946+ww,y-2,83,nn,20,I,True)
t(846,434,376,'Tháng gốc → dự báo 1 tháng (tin)',20,L)
t(846,478,374,'MAE kiểm thử chung (tin)\nTrung bình 3 tháng   3,833\nGiữ tháng cuối          2,375',20,I,True)
t(64,597,1152,'Chênh lệch cơ cấu chưa đo được thiếu hụt nhân lực. Dự báo chỉ áp dụng cho mẫu tin.',23,I,True)

# Slide 23
start(23)
t(64,165,1150,'Kiểm tra cùng một chỉ số từ đầu vào đến Dashboard',27,C,True)
for i,(n,label,caption) in enumerate([('01','MinIO','Mở tệp Bronze'),('02','Airflow','Xem lần chạy Silver'),('03','Trino','Đếm mã tin ở Gold'),('04','Superset','Đối chiếu KPI 01')]):
 x=64+294*i;t(x,247,227,n,22,C,True)
 if i<3:arrow(x+54,265,x+258,C)
 t(x,297,276,label,34,W,True);t(x,365,270,caption,22,A)
rect(64,451,1152,143,I)
t(94,472,713,'SELECT COUNT(DISTINCT job_id)\nFROM delta.jobs.fact_job_posting',28,W,True)
t(826,473,354,'17.508 tin',44,C,True,'r')
t(851,543,329,'Mốc đối soát toàn kỳ',19,A,False,'r')

# Slide 24
start(24)
for i,(name,color,ls) in enumerate([('Đã triển khai',B,['Kho ba tầng cho 3 nguồn','Pipeline chuẩn hóa và NER','Mô hình Gold và Dashboard']),('Giới hạn',I,['Mẫu lệch nguồn, thiếu dữ liệu','NER còn nhận diện dư','Ít kỳ dự báo, lệch mã DAG']),('Ưu tiên tiếp theo',G,['Mở rộng thu thập định kỳ','Rà nhãn NER, kiểm tra dữ liệu','Kiểm tra dự báo, sửa lịch DAG'])]):
 x=64+i*391;line(x,208,x+359,208,color,5);t(x,236,355,name,31,I,True)
 for j,txt in enumerate(ls):
  y=327+j*70;dot(x+6,y+15,5,color);t(x+27,y,338,txt,23,I)
t(64,588,1152,'Bước kiểm chứng tiếp theo là lặp lại phép so sánh trên nhiều nguồn và nhiều kỳ.',24,I,True)

# Slide 25
start(25)
hero()
t(64,73,651,'KẾT LUẬN    /    HỎI ĐÁP',20,C,True)
t(60,165,648,'Từ dữ liệu phân tán\nđến kết quả có thể\nđối soát',53,W,True)
t(64,408,644,'Kho tập trung cho phép truy về từng nguồn\nvà bổ sung kỳ dữ liệu để đối chiếu.',25,A)
line(64,535,674,535,'345369')
t(64,571,657,'Xin chân thành cảm ơn quý thầy cô\nđã theo dõi và lắng nghe.',29,W,True)
t(993,638,209,'Q&A',32,C,True,'r')
assert len(P.slides)==25
P.save(out/'Data_Lakehouse_Bao_Ve_V5_Final_25Slides.pptx')
