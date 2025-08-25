import urllib.request
import urllib.error
from bs4 import BeautifulSoup
import re
import xlwt

baseurl="https://movie.douban.com/top250?start=0&filter="

def geturl(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36'
    }

    req=urllib.request.Request(url,headers=headers)

    html = ""

    try:
        resp =urllib.request.urlopen(req)
        html = resp.read().decode("utf-8")
    except urllib.error.URLError as e:
        if hasattr(e, "code"):
            print(e.code)
        if hasattr(e, "reason"):
            print(e.reason)
    return html

findLink = re.compile(r'<a href="(.*?)">')
findImg = re.compile(r'<img.*src="(.*?)" alt="(.*?)"', re.S)
findTitle = re.compile(r'<span class="title">(.*?)</span>')
findRating = re.compile(r'<span class="rating_num"property="v:average">(.*?)</span>')
findJudge = re.compile(r'<span class="judge">(.*?)人评价</span>')
inq = re.compile(r'<span class="inq">(.*?)</span>')
findBd = re.compile(r'<p class="">(.*)</p>(.*)<div', re.S)
dataList = []


def analysisData(Baseurl):
    for i in range(0,10):
        url=Baseurl+str(i * 25)
        html=geturl(url)
        soup=BeautifulSoup(html,"html5lib")
        for item in soup.find_all('div',class_='item'):
            item=str(item)
            data =[]
            link = re.findall(findLink,item)[0]
            data.append(link)
            img = re.findall(findImg, item)[0]
            title=re.findall(findTitle,item)
            if len(title)== 2:
                titlename=title[0]+title[1].replace(u'\xa0', '')
            else:
                titlename=title[0]+""
            data.append(titlename)
            pf = re.findall(findRating,item)[0]
            data.append(pf)
            pjrs = re.findall(findJudge,item)[0]
            data.append(pjrs)
            inqIofo = re.findall(inq,item)
            if len(inqIofo) == 0:
                data.append(" ")
            else:
                data.append(inqIofo[0])
            bd = re.findall(findBd,item)[0]
            bd[0].replace(u'\xa0','').replace('<br/>','')
            bd = re.sub('<\\s*b\\s*r\\s*/\\s*>',"",bd[0])
            bd = re.sub('(\\s+)?','',bd)
            data.append(bd)
            dataList.append(data)
    return dataList

def main():
    analysisData(baseurl)
    savepath=r"C:\\Users\\PC\\Desktop\\爬豆瓣.xlsx"
    book = xlwt.Workbook(encoding='utf-8',style_compression=0)
    sheet = book.add_sheet("豆瓣电影TOP250",cell_overwrite_ok=True)
    col = ("电影详情链接", "图片链接", "电影中/外文名", "评分", "评论人数", "概况", "相关信息")
    print(len(dataList))
    for i in range(0,7):
        sheet.write(0,i,col[i])
    for i in range(0,250):
        print("正在保存第"+str((i+1))+"条")
        data=dataList[i]
        for j in range(len(data)):
            sheet.write(i+1,j,data[j])
    book.save(savepath)

if __name__ == '__main__':
    main()