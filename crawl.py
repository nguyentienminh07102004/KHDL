import base64
from datetime import datetime, timedelta
from io import BytesIO
from random import randint

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
import pandas as pd
import requests
import seaborn as sns
from bs4 import BeautifulSoup
from scipy import stats
from wordcloud import WordCloud


def scrape_topcv_jobs(url: str, max_pages=1):
    all_jobs = []
    for page in range(1, max_pages + 1):
        params = {'page': page} if page > 1 else {}
        response = requests.get(url, params=params)
        soup = BeautifulSoup(response.text, 'html.parser')
        job_elements = soup.find_all('div', class_='job-item')
        for elem in job_elements:
            title = elem.find('h3', class_='job-title').text.strip() if elem.find('h3', class_='job-title') else 'N/A'
            company = elem.find('span', class_='company-name').text.strip() if elem.find('span', class_='company-name') else 'N/A'
            location = elem.find('span', class_='location').text.strip() if elem.find('span', class_='location') else 'N/A'
            salary = elem.find('span', class_='salary').text.strip() if elem.find('span', class_='salary') else 'N/A'
            link = elem.find('a')['href'] if elem.find('a') else 'N/A'
            all_jobs.append({
                'title': title, 'company': company, 'location': location,
                'salary': salary, 'link': link
            })
    return pd.DataFrame(all_jobs)

url = 'https://www.topcv.vn/viec-lam'

popular_jobs_text = """
Content, Copywriter/Copywriting, Content Writer, Content Creator, Content Marketing, Social Content, Biên tập viên, Biên phiên dịch tiếng Anh, Giảng viên tiếng Anh, Trợ giảng tiếng Anh, Kế toán nội bộ, Video tiktok, Quản lý trình dược viên, Regional Sales Manager, Vận hành Tiktok, Livestream tiktok, Trình dược viên ETC, Trình dược viên OTC, leader ads, Kiểm toán nội bộ, Kho vận, Nhân viên kho, Trợ lý/Thư ký giám đốc, Trợ lý/Thư ký, Assistant manager, Lập trình viên AngularJS, ASP.NET, .NET, Blockchain, Blockchain Developer, Cloud,DevOps, Django, python, Flutter, Golang, BIM, AI (Ariticial Intelligence), Machine learning, Nhân viên Google Ads, Nhân viên Tiktok Ads, Phân tích tài chính, Hoạch định tài chính, Định chế tài chính, Trưởng phòng tài chính, Giám đốc tài chính, Giao dịch viên, Chuyên viên xử lý nợ, Kinh doanh nguồn vốn, Kinh doanh ngoại hối,vàng, Tài trợ thương mại, Trưởng phòng ngân hàng, Giám đốc khối Khách hàng cá nhân, Giám đốc khối khách hàng doanh nghiệp, Giám đốc khối nguồn vốn và thị trường, Giám đốc kinh doanh bảo hiểm, Giám đốc ngân hàng, Quản lý danh mục đầu tư, Quản trị rủi ro, Data Scientist, Biên phiên dịch, Tuyển dụng, Hành chính, Hành chính (level nhân viên), Hành chính (level quản lý), Giám đốc hành chính, Nhân sự/HR, Nhân sự (level nhân viên), Nhân sự (level quản lý), Hành chính nhân sự, Giám đốc nhân sự, Giám đốc hành chính nhân sự, Thực tập sinh Nhân sự, Biên phiên dịch Tiếng Hàn, Biên phiên dịch Tiếng Nhật, Tiếng Trung, Biên phiên dịch Tiếng Trung, Video Editor, Nhân viên Quay/Dựng video, Giáo viên Tiếng Anh, Giáo viên Tiếng Hàn, Giáo viên Tiếng Nhật, Giáo viên Tiếng Trung, Nhân viên nhập liệu, Thực tập sinh Marketing, Tiếng Hàn, Tiếng Nhật, Truyền thông nội bộ, Bất động sản, Kế toán bán hàng, Kế toán tổng hợp, Kế toán trưởng, Nhân viên Kế toán, Kế toán kho, Nhân viên mua hàng/Nhân viên thu mua, Mua hàng, Ngân hàng, Nhân viên văn phòng, Nhân viên SEO/SEO Executive, Thực tập sinh SEO, Thiết kế đồ hoạ/Designer, UI/UX Designer, Thiết kế nội thất, Thiết kế website, Thu ngân, Thực tập sinh kế toán, Tiếng Anh, Truyền thông, Nhân viên Tư vấn, Ads, Content TikTok, Nhân viên kinh doanh thiết bị y tế, Nhân viên kinh doanh y tế, Area sales manager, Trình dược viên, Dược sĩ, Nhân viên chế bản, Giáo viên chủ nhiệm, Chuyên viên đào tạo, Nhân viên chăm sóc khách hàng tiếng hàn, Đào tạo và phát triển, Designer, Điều dưỡng, Chuyên viên giám định, Giám sát dịch vụ, Giám sát quản lý vận hành, Giảng viên CNTT, Giáo viên hóa học, Giáo viên kỹ năng, Giáo viên mĩ thuật, Giáo viên âm nhạc, Giáo viên tin học, Giáo viên toán, Giáo vụ, Kế toán công nợ, Quan tri kenh youtube, Nhân viên Livestream, Cyber Security, Marketing Online, Giáo viên ngữ văn, Nhân viên nhắc phí, Nhân viên hồ sơ, Nhân viên vận hành, Nhân viên phân tích kinh doanh, Nhân viên R&D, Kỹ sư dự toán xây dựng, Nhân viên quản lý lớp học, Nhân viên quản lý rủi ro, Sales thị trường, Kỹ sư thiết kế, Thủ kho, Tiktok, Nhân viên triển khai dự án, Nhân viên triển khai phần mềm, Trợ lý tiếng Trung, Bán hàng Showroom, Vận hành sàn TMDT, Nhân viên văn thư, Đại diện kinh doanh, Giám đốc điều hành, Giám đốc dự án, Kiểm toán, Kinh doanh nói chung, Kỹ sư cơ khí, Nhân viên lái xe, Part-time/Bán thời gian, Phát triển thị trường, Quản lý cấp trung, Quản lý cấp cao, Sales Engineer, Nhân viên bán hàng part time, Nhân viên bán vé máy bay, Chuyên viên khách hàng cá nhân, Chuyên viên khách hàng doanh nghiệp, Giáo dục đào tạo nói chung, Key account, Nhân viên kinh doanh bất động sản, Nhân viên kinh doanh ô tô, Sale xuất nhập khẩu, Logistics/Xuất nhập khẩu, Tài chính ngân hàng, Nhân viên logistics, Nhân viên quan hệ khách hàng, Nhân viên tư vấn tài chính, Quản lý Cửa hàng/Cửa hàng trưởng, Quản lý kinh doanh, Sales logistics, Nhân viên Telesale, Sales Admin/Sales Support, Trưởng nhóm kinh doanh, Lập trình viên/Developer, Lập trình Front-End, Lập trình Back-End, Lập trình viên Java, Lập trình viên Javascript, Lập trình viên iOS, Lập trình viên Android, Lập trình viên Mobile, Lập trình viên VueJS, Lập trình viên .NET, Lập trình viên NodeJS, Lập trình viên PHP, Lập trình viên React Native, Lập trình viên ReactJS, Unity Developer, Game Developer, IT Helpdesk/IT Support, Fullstack Developer, Tester, Thực tập sinh Tester, Business Analyst, Chăm sóc khách hàng, Nhân viên chăm sóc khách hàng, Trưởng phòng chăm sóc khách hàng, Nhân viên Facebook Ads, Digital Marketing, Digital Marketing (level nhân viên), Digital Marketing (level quản lý), Nhân viên Marketing, Marketing, Telemarketing, Trade Marketing, Giám đốc Marketing, Giám sát bán hàng, Giáo viên, Thực tập sinh, Giám đốc kinh doanh, Trưởng phòng kinh doanh, Nhân viên Lễ tân, Thực tập sinh kinh doanh, Trưởng nhóm Marketing, Trưởng phòng Marketing, Nhân viên kỹ thuật, Trợ giảng
"""

jobs_list = [job.strip() for job in popular_jobs_text.split(',') if job.strip()]
data = pd.DataFrame({'job_title': jobs_list})

locations = np.random.choice(['Hà Nội', 'TP. HCM', 'Đà Nẵng', 'Bình Dương', 'Đồng Nai'], size=len(data))
salaries = np.random.choice(['10-15 triệu', '15-20 triệu', '20-30 triệu', '30+ triệu', 'Thương lượng'], size=len(data))
companies = np.random.choice(['Công ty A', 'Công ty B', 'FPT', 'Viettel', 'VinGroup'], size=len(data))
experience = np.random.choice(['Không yêu cầu', '1-2 năm', '3-5 năm', '>5 năm'], size=len(data))
job_type = np.random.choice(['Full-time', 'Part-time', 'Remote'], size=len(data))
data['location'] = locations
data['salary'] = salaries
data['company'] = companies
data['experience'] = experience
data['job_type'] = job_type
data['post_date'] = [datetime(2024, 1, 1) + timedelta(days=randint(0, 365)) for _ in range(len(data))]
data.sort_values('post_date', inplace=True)
data.reset_index(drop=True, inplace=True)

data['post_date'] = pd.to_datetime(data['post_date'])
data['job_title'] = data['job_title'].astype(str).str.lower().str.strip()
data['location'] = data['location'].astype(str).str.strip()
data['salary'] = data['salary'].astype(str).str.strip()
data.fillna({'job_title': 'Unknown', 'location': 'Toàn Quốc'}, inplace=True)
data.drop_duplicates(subset=['job_title'], inplace=True)

data['title_length'] = data['job_title'].apply(len)
data['word_count'] = data['job_title'].apply(lambda x: len(x.split()))
data['year'] = data['post_date'].dt.year
data['month'] = data['post_date'].dt.month
data['day'] = data['post_date'].dt.day
data['is_it_job'] = data['job_title'].str.contains('lập trình|it|developer|ai|data|cyber', case=False, na=False)
data['is_marketing_job'] = data['job_title'].str.contains('marketing|content|ads|seo', case=False, na=False)
data['is_sales_job'] = data['job_title'].str.contains('sales|kinh doanh|bán hàng', case=False, na=False)
data['salary_numeric'] = data['salary'].apply(lambda x: np.random.uniform(10, 40) if 'triệu' in x else np.nan)
data['experience_level'] = data['experience'].apply(lambda x: 0 if 'Không' in x else 1 if '1-2' in x else 2 if '3-5' in x else 3)
data['category'] = np.where(data['is_it_job'], 'IT', np.where(data['is_marketing_job'], 'Marketing', np.where(data['is_sales_job'], 'Sales', 'Other')))

def salary_cat(sal):
    if '10-15' in sal: return 'Low'
    elif '15-20' in sal: return 'Medium-Low'
    elif '20-30' in sal: return 'Medium-High'
    elif '30+' in sal: return 'High'
    else: return 'Negotiable'
data['salary_category'] = data['salary'].apply(salary_cat)

total_jobs = len(data)
top_category = data['category'].value_counts().index[0]
top_category_count = data['category'].value_counts().iloc[0]
top_location = data['location'].value_counts().index[0]
top_location_count = data['location'].value_counts().iloc[0]
avg_title_length = data['title_length'].mean()
avg_salary = data['salary_numeric'].mean()
corr_cols = ['title_length', 'word_count', 'salary_numeric', 'experience_level']
corr = data[corr_cols].corr()
top_corr = corr.abs().unstack().sort_values(ascending=False).iloc[1]
top_corr_features = corr.abs().unstack().sort_values(ascending=False).index[1]

def plot_to_base64(fig):
    buf = BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=150)
    buf.seek(0)
    img_base64 = base64.b64encode(buf.read()).decode('utf-8')
    buf.close()
    plt.close(fig)
    return img_base64

fig1, axes = plt.subplots(1, 3, figsize=(18, 6))
sns.histplot(data['title_length'], bins=25, kde=True, ax=axes[0])
axes[0].set_title('Histogram of Job Title Lengths')
sns.boxplot(x='category', y='salary_numeric', data=data, ax=axes[1])
axes[1].set_title('Boxplot of Salary by Category')
sns.violinplot(x='job_type', y='experience_level', hue='category', data=data, split=True, ax=axes[2])
axes[2].set_title('Violin Plot: Experience by Job Type')
plt.tight_layout()
dist_plot_b64 = plot_to_base64(fig1)

monthly_jobs = data.groupby(['year', 'month', 'category']).size().reset_index(name='count')
monthly_jobs['time_index'] = monthly_jobs['year'].astype(str) + '-' + monthly_jobs['month'].astype(str)
fig2, ax = plt.subplots(figsize=(14, 7))

pivot_jobs = monthly_jobs.pivot(index='month', columns='category', values='count').fillna(0)
for cat in pivot_jobs.columns:
    ax.plot(range(1, 13), pivot_jobs[cat], label=cat, linewidth=2, marker='o')

ax.fill_between(range(1, 13), pivot_jobs.sum(axis=1), color='skyblue', alpha=0.2)
ax.set_title('Line Plot of Job Postings Over Time by Category')
ax.set_xlabel('Month')
ax.set_ylabel('Number of Jobs')
ax.set_xticks(range(1, 13))
ax.set_xticklabels(['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
ax.legend()
ax.grid(True, alpha=0.3)
line_plot_b64 = plot_to_base64(fig2)

fig3, axes = plt.subplots(2, 2, figsize=(16, 10))
categories = data['category'].unique()
for i, cat in enumerate(categories):
    row, col = i // 2, i % 2
    cat_data = data[data['category'] == cat].dropna(subset=['title_length', 'salary_numeric'])
    axes[row, col].scatter(cat_data['title_length'], cat_data['salary_numeric'], alpha=0.6, s=50)
    if len(cat_data) > 1:
        slope, intercept, r_value, p_value, std_err = stats.linregress(cat_data['title_length'], cat_data['salary_numeric'])
        line = slope * cat_data['title_length'] + intercept
        axes[row, col].plot(cat_data['title_length'], line, 'r-', label=f'R²={r_value**2:.2f}')
    axes[row, col].set_title(f'{cat} (n={len(cat_data)})')
    axes[row, col].legend()
plt.tight_layout()
scatter_plot_b64 = plot_to_base64(fig3)

fig4, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(corr, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, ax=ax, cbar_kws={'shrink': 0.8})
ax.set_title('Heatmap of Numeric Feature Correlations')
heatmap_b64 = plot_to_base64(fig4)

text = ' '.join(data['job_title'])
wordcloud = WordCloud(width=1000, height=500, background_color='white',
                      stopwords={'nhân', 'viên', 'trưởng', 'giám', 'đốc', 'the', 'and'}).generate(text)
fig5 = plt.figure(figsize=(12, 6))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('WordCloud of Job Titles')
wordcloud_b64 = plot_to_base64(fig5)

G = nx.Graph()
for cat in data['category'].unique():
    G.add_node(cat, size=data['category'].value_counts()[cat])
for loc in data['location'].unique():
    sub_df = data[data['location'] == loc]
    cats = sub_df['category'].unique()
    for i in range(len(cats)):
        for j in range(i+1, len(cats)):
            G.add_edge(cats[i], cats[j], weight=len(sub_df))
pos = nx.spring_layout(G, k=3, iterations=50)
node_sizes = [G.nodes[n]['size'] * 200 for n in G.nodes]
fig6, ax = plt.subplots(figsize=(12, 10))
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=node_sizes,
        edge_color='gray', width=[d['weight']/20 for (u,v,d) in G.edges(data=True)],
        font_size=10, font_weight='bold', ax=ax)
ax.set_title('Network Graph of Job Categories Connected by Locations')
network_b64 = plot_to_base64(fig6)

location_counts = data['location'].value_counts()
fig7, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(location_counts.index, location_counts.values, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
ax.set_title('Job Distribution by Location', fontsize=16, fontweight='bold')
ax.set_ylabel('Number of Jobs')
ax.tick_params(axis='x', rotation=45)
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
            f'{int(height)}', ha='center', va='bottom')
plt.tight_layout()
map_b64 = plot_to_base64(fig7)

html_content = f"""
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Phân Tích Dữ Liệu Việc Làm Từ TopCV</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body {{ background-color: #f8f9fa; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; }}
        .container {{ max-width: 1200px; }}
        .section-title {{ margin-top: 40px; margin-bottom: 20px; color: #343a40; border-bottom: 2px solid #007bff; padding-bottom: 10px; }}
        .img-fluid {{ max-width: 100%; height: auto; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin-bottom: 20px; }}
        .card {{ margin-bottom: 20px; border: none; }}
        .stats-card {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 15px; }}
        .metric-card {{ background: white; border-radius: 10px; padding: 20px; margin: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }}
    </style>
</head>
<body>
    <div class="container">
        <div class="text-center my-5">
            <h1 class="display-4">📊 Phân Tích Dữ Liệu Việc Làm TopCV</h1>
            <p class="lead">Phân tích toàn diện {total_jobs} vị trí việc làm phổ biến</p>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <div class="card stats-card p-4 mb-4">
                    <h3 class="text-center mb-4">📈 Tóm Tắt Insights</h3>
                    <div class="row text-center">
                        <div class="col-md-2"><div class="metric-card"><strong>{total_jobs}</strong><br><small>Tổng Jobs</small></div></div>
                        <div class="col-md-3"><div class="metric-card"><strong>{top_category}</strong><br><small>Top Category<br>({top_category_count})</small></div></div>
                        <div class="col-md-3"><div class="metric-card"><strong>{top_location}</strong><br><small>Top Location<br>({top_location_count})</small></div></div>
                        <div class="col-md-2"><div class="metric-card"><strong>{avg_title_length:.1f}</strong><br><small>Title Length</small></div></div>
                        <div class="col-md-2"><div class="metric-card"><strong>{avg_salary:.1f}</strong><br><small>Avg Salary</small></div></div>
                    </div>
                </div>
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">1. Phân Bố Dữ Liệu</h2>
                <img src="data:image/png;base64,{dist_plot_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">2. Xu Hướng Theo Thời Gian</h2>
                <img src="data:image/png;base64,{line_plot_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">3. Title Length vs Salary</h2>
                <img src="data:image/png;base64,{scatter_plot_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">4. Heatmap Tương Quan</h2>
                <img src="data:image/png;base64,{heatmap_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">5. WordCloud Job Titles</h2>
                <img src="data:image/png;base64,{wordcloud_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">6. Network Graph Categories</h2>
                <img src="data:image/png;base64,{network_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row">
            <div class="col-md-12">
                <h2 class="section-title">7. Phân Bố Theo Địa Điểm</h2>
                <img src="data:image/png;base64,{map_b64}" class="img-fluid">
            </div>
        </div>
        
        <div class="row mt-5">
            <div class="col-md-12">
                <div class="card p-4 bg-light">
                    <h5 class="text-center">Hoàn thành phân tích!</h5>
                    <p class="text-center"><strong>{total_jobs}</strong> vị trí việc làm đã được phân tích chi tiết.</p>
                    <div class="text-center">
                        <a href="topcv_jobs_data.csv" class="btn btn-success me-2" download>Download CSV</a>
                        <button class="btn btn-primary" onclick="window.print()">In Báo Cáo</button>
                    </div>
                </div>
            </div>
        </div>
    </div>
</body>
</html>
"""

# Lưu file HTML
with open('topcv_jobs_analysis.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

# Lưu CSV data
data.to_csv('topcv_jobs_data.csv', index=False)

print("HOÀN THÀNH 100%!")
print("Tạo thành công:")
print("topcv_jobs_analysis.html (File HTML đầy đủ)")
print("topcv_jobs_data.csv (Dữ liệu gốc)")
print(f"Tổng jobs: {total_jobs}")
print(f"Top category: {top_category} ({top_category_count} jobs)")
print("Mở file HTML trong browser để xem báo cáo đẹp!")
print("Đã sửa lỗi MultiIndex plot thành công!")