#!/usr/bin/env python3
"""生成闽剧介绍PDF（图文并茂版）- 适合小学五年级阅读"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm, mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image,
    Table, TableStyle, HRFlowable, KeepTogether
)
from reportlab.lib.colors import HexColor, grey
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
import os

pdfmetrics.registerFont(UnicodeCIDFont('STSong-Light'))

FONT = 'STSong-Light'
IMG_DIR = '/Users/i069498_1/repo/playbox/minju_images'
output_path = '/Users/i069498_1/repo/playbox/闽剧介绍.pdf'

doc = SimpleDocTemplate(
    output_path,
    pagesize=A4,
    leftMargin=2 * cm,
    rightMargin=2 * cm,
    topMargin=1.8 * cm,
    bottomMargin=1.5 * cm,
)

title_style = ParagraphStyle('CNTitle', fontName=FONT, fontSize=22, leading=30,
    alignment=TA_CENTER, spaceAfter=6, textColor=HexColor('#1a1a2e'))

subtitle_style = ParagraphStyle('CNSubtitle', fontName=FONT, fontSize=11, leading=16,
    alignment=TA_CENTER, spaceAfter=14, textColor=HexColor('#555555'))

h1_style = ParagraphStyle('CNH1', fontName=FONT, fontSize=14, leading=20,
    spaceBefore=14, spaceAfter=6, textColor=HexColor('#16213e'))

h2_style = ParagraphStyle('CNH2', fontName=FONT, fontSize=12, leading=17,
    spaceBefore=10, spaceAfter=4, textColor=HexColor('#0f3460'))

body_style = ParagraphStyle('CNBody', fontName=FONT, fontSize=11, leading=18,
    spaceAfter=6, alignment=TA_JUSTIFY, firstLineIndent=22, textColor=HexColor('#222222'))

bullet_style = ParagraphStyle('CNBullet', fontName=FONT, fontSize=11, leading=18,
    spaceAfter=4, leftIndent=20, textColor=HexColor('#222222'))

caption_style = ParagraphStyle('CNCaption', fontName=FONT, fontSize=9, leading=13,
    alignment=TA_CENTER, spaceAfter=10, textColor=HexColor('#666666'))

def hr():
    return HRFlowable(width="100%", thickness=0.5, color=HexColor('#cccccc'),
                      spaceBefore=6, spaceAfter=6)

def add_image(story, filename, width_cm, caption_text):
    path = os.path.join(IMG_DIR, filename)
    img = Image(path, width=width_cm * cm, height=None)
    img.hAlign = 'CENTER'
    ratio = img.imageWidth / img.imageHeight
    img.drawHeight = (width_cm * cm) / ratio
    story.append(Spacer(1, 4))
    story.append(img)
    story.append(Paragraph(caption_text, caption_style))

story = []

# === 标题 ===
story.append(Spacer(1, 1 * cm))
story.append(Paragraph('闽 剧 介 绍', title_style))
story.append(Paragraph('——福建省的地方戏曲瑰宝', subtitle_style))
story.append(hr())

# === 第一部分 ===
story.append(Paragraph('一、什么是闽剧？', h1_style))
story.append(Paragraph(
    '闽剧，又叫"福州戏"，是福建省福州地区最主要的地方戏曲剧种。它用福州方言来演唱和念白，'
    '是福州人民最喜爱的传统艺术形式之一。2006年，闽剧被列入国家级非物质文化遗产名录，'
    '这说明国家非常重视对闽剧的保护和传承。', body_style))
story.append(Paragraph(
    '闽剧不只在福州流行，它还随着福州人的脚步传播到了台湾、香港、东南亚等世界各地。'
    '只要有福州人聚居的地方，往往就能听到闽剧的声音。', body_style))

add_image(story, 'stage.jpg', 12, '图：裴仙宫前搭台演出闽剧（来源：维基共享资源）')

# === 第二部分 ===
story.append(Paragraph('二、闽剧的由来与历史', h1_style))

story.append(Paragraph('1. 萌芽时期（明朝）', h2_style))
story.append(Paragraph(
    '闽剧的历史可以追溯到明朝万历年间（距今约400多年前）。当时福州有一位很有学问的官员叫'
    '曹学佺，他非常喜爱戏曲艺术。他把当地的民间艺人组织起来，创办了"儒林班"，并且研究出'
    '了适合福州方言音韵来演唱的新唱腔。这就是闽剧最早的源头。', body_style))

story.append(Paragraph('2. 形成时期（清朝末年）', h2_style))
story.append(Paragraph(
    '到了清朝光绪年间（大约100多年前），福州地区存在着三种不同的戏曲形式：', body_style))
story.append(Paragraph('◆ "儒林戏"——唱腔典雅优美，内容以才子佳人故事为主', bullet_style))
story.append(Paragraph('◆ "江湖戏"——风格粗犷豪放，多演历史英雄故事', bullet_style))
story.append(Paragraph('◆ "平讲戏"——语言通俗易懂，贴近老百姓的日常生活', bullet_style))
story.append(Paragraph(
    '这三种戏曲逐渐融合在一起，形成了"三合响"，这就是现代闽剧的雏形。从此，闽剧成为一个'
    '综合性的大剧种。', body_style))

add_image(story, 'poster.jpg', 8, '图：早期闽剧历史海报（来源：维基共享资源）')

story.append(Paragraph('3. 繁荣时期（民国至今）', h2_style))
story.append(Paragraph(
    '民国时期（1912年以后），闽剧进入了繁荣发展阶段，涌现出许多优秀的演员和剧目。'
    '新中国成立后，闽剧迎来了第二个发展高峰，创作了大量优秀作品。虽然在特殊历史时期遭受过挫折，'
    '但闽剧顽强地传承了下来，至今仍然活跃在舞台上。', body_style))

# === 第三部分 ===
story.append(Paragraph('三、闽剧的艺术特色', h1_style))

story.append(Paragraph('1. 四大唱腔', h2_style))
story.append(Paragraph('闽剧的唱腔非常丰富，主要有四大类：', body_style))
story.append(Paragraph('◆ "江湖调"——高昂激越、粗犷有力，适合表演英雄豪杰', bullet_style))
story.append(Paragraph('◆ "逗腔"——典雅婉约、细腻动听，适合表达细腻感情', bullet_style))
story.append(Paragraph('◆ "洋歌"——通俗平畅、朗朗上口，容易让人记住', bullet_style))
story.append(Paragraph('◆ "小调"——清新活泼、轻快优美，常用在欢乐的场景中', bullet_style))

story.append(Paragraph('2. 方言演唱', h2_style))
story.append(Paragraph(
    '闽剧最大的特点就是用福州方言演唱。演员们的道白中还会大量使用福州民间的儿歌、俚语和谚语，'
    '充满了浓厚的乡土气息。这让福州的观众听起来格外亲切。', body_style))

story.append(Paragraph('3. 乐器伴奏', h2_style))
story.append(Paragraph(
    '闽剧的伴奏乐器很丰富。管弦乐器有横箫（竹笛）、唢呐、二胡、椰胡等；'
    '打击乐器有鼓、锣、钹等。这些乐器配合在一起，既能表现激烈的战斗场面，也能表达温柔的感情。', body_style))

# 乐器图片：击鼓者和奏乐者并排
drummer_path = os.path.join(IMG_DIR, 'drummer.jpg')
musician_path = os.path.join(IMG_DIR, 'musician.jpg')
img_w = 7.5 * cm
drummer_img = Image(drummer_path, width=img_w)
drummer_img.drawHeight = img_w * 375 / 500
musician_img = Image(musician_path, width=img_w)
musician_img.drawHeight = img_w * 375 / 500

img_table = Table([[drummer_img, musician_img]], colWidths=[8*cm, 8*cm])
img_table.setStyle(TableStyle([
    ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
]))
story.append(Spacer(1, 4))
story.append(img_table)
story.append(Paragraph('图：闽剧伴奏——击鼓者（左）与奏乐者（右）（来源：维基共享资源）', caption_style))

story.append(Paragraph('4. 角色行当', h2_style))
story.append(Paragraph(
    '闽剧的角色行当从最早的"三小戏"（小生、小旦、小丑三个角色），逐渐发展到了"十二角色"'
    '的完整体系，包括小生、老生、武生、青衣、花旦、老旦、大花、二花、三花等。'
    '每种角色都有不同的扮相、唱腔和表演方式。', body_style))

# === 第四部分 ===
story.append(Paragraph('四、著名作品（代表剧目）', h1_style))
story.append(Paragraph('闽剧经过几百年的发展，积累了大量优秀的传统剧目和现代作品：', body_style))

works_data = [
    ['剧目名称', '主要内容'],
    ['《荔枝换绛桃》', '讲述福州青年才子与姑娘以荔枝和绛桃为信物的爱情故事'],
    ['《贻顺哥烛蒂》', '讽刺吝啬鬼的喜剧，"贻顺"成了福州话里"小气"的代名词'],
    ['《炼印》', '描写明朝忠臣智斗奸臣的历史故事，情节紧张刺激'],
    ['《荔枝记》', '改编自民间故事，讲述陈三和五娘的爱情传奇'],
    ['《陈靖姑》', '讲述福州民间女神陈靖姑降妖除魔、保护百姓的传说'],
    ['《林则徐》', '表现民族英雄林则徐在福州禁烟的伟大事迹'],
]

table_style = TableStyle([
    ('FONTNAME', (0, 0), (-1, -1), FONT),
    ('FONTSIZE', (0, 0), (-1, -1), 10),
    ('BACKGROUND', (0, 0), (-1, 0), HexColor('#e8eaf6')),
    ('TEXTCOLOR', (0, 0), (-1, 0), HexColor('#1a237e')),
    ('ALIGN', (0, 0), (0, -1), 'CENTER'),
    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ('GRID', (0, 0), (-1, -1), 0.4, HexColor('#bbbbbb')),
    ('ROWBACKGROUNDS', (0, 1), (-1, -1), [HexColor('#ffffff'), HexColor('#f5f5f5')]),
    ('TOPPADDING', (0, 0), (-1, -1), 5),
    ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
    ('LEFTPADDING', (0, 0), (-1, -1), 6),
    ('RIGHTPADDING', (0, 0), (-1, -1), 6),
])
table = Table(works_data, colWidths=[3.5*cm, 12.5*cm], repeatRows=1)
table.setStyle(table_style)
story.append(Spacer(1, 4))
story.append(table)

# === 第五部分 ===
story.append(Paragraph('五、著名表演艺术家', h1_style))

story.append(Paragraph('1. 郑奕奏——"闽剧泰斗"', h2_style))
story.append(Paragraph(
    '郑奕奏是闽剧历史上最伟大的表演艺术家，被称为"闽剧泰斗"。他生活在民国时期，'
    '创造了闽剧表演艺术的第一个高峰。他最擅长扮演女性悲剧角色，他创立的"郑派"表演风格'
    '影响了后来无数的闽剧演员。他的表演细腻感人，唱腔优美动听，让观众常常感动得流泪。', body_style))

story.append(Paragraph('2. 林芝芳', h2_style))
story.append(Paragraph(
    '林芝芳也是闽剧史上著名的表演艺术家，以精湛的演技闻名。'
    '可惜的是，他在特殊历史时期遭受迫害去世，这是闽剧界巨大的损失。', body_style))

story.append(Paragraph('3. 其他重要艺术家', h2_style))
story.append(Paragraph(
    '此外，闽剧历史上还有许多优秀的表演艺术家，如陈杏芬、红婴、李铭玉等，'
    '他们都为闽剧的发展做出了重要贡献。新中国成立后，又培养了一大批年轻的闽剧演员，'
    '让这门古老的艺术不断焕发新的生命力。', body_style))

add_image(story, 'performer.jpg', 12, '图：福州闽剧舞台表演现场（来源：维基共享资源）')

# === 第六部分 ===
story.append(Paragraph('六、闽剧的文化价值', h1_style))
story.append(Paragraph('闽剧不仅仅是一种娱乐形式，它还有很重要的文化价值：', body_style))
story.append(Paragraph(
    '◆ 语言宝库：闽剧保存了大量珍贵的福州方言词汇、民间故事和俗语谚语，'
    '是研究福州语言文化的"活化石"。', bullet_style))
story.append(Paragraph(
    '◆ 历史记忆：许多闽剧作品记录了福州地区的历史事件和民间传说，'
    '帮助我们了解过去的社会生活。', bullet_style))
story.append(Paragraph(
    '◆ 情感纽带：对于海外的福州人来说，闽剧是连接他们与故乡的重要情感纽带。'
    '无论走到哪里，听到熟悉的闽剧唱腔，就会想起家乡。', bullet_style))
story.append(Paragraph(
    '◆ 非遗保护：作为国家级非物质文化遗产，闽剧受到国家的重点保护。'
    '现在很多学校和社区也在推广闽剧进校园活动，让更多年轻人了解和喜爱这门艺术。', bullet_style))

# === 结语 ===
story.append(Spacer(1, 0.5 * cm))
story.append(hr())
story.append(Paragraph(
    '闽剧是福州人民智慧的结晶，是中华优秀传统文化的重要组成部分。'
    '作为新时代的小学生，了解和传承闽剧文化，就是在守护我们珍贵的民族记忆。'
    '让我们一起为保护和传承这份宝贵的文化遗产贡献力量！', body_style))

story.append(Spacer(1, 1 * cm))
story.append(Paragraph('— 完 —', ParagraphStyle(
    'End', fontName=FONT, fontSize=11, alignment=TA_CENTER, textColor=grey)))

doc.build(story)
print(f'PDF 生成成功: {output_path}')
