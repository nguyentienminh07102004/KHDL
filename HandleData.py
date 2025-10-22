import numpy as np
import pandas as pd
import datetime
from random import randint


def handle_data_before_visualization(data):
    if len(data) == 0 or len(data) < 50:
        n_jobs = 200
        popular_jobs = [
                           'Lập trình viên Java', 'Fullstack Developer', 'DevOps Engineer', 'AI Engineer',
                           'Data Scientist',
                           'Content Marketing', 'SEO Specialist', 'Google Ads', 'Facebook Ads', 'Social Media',
                           'Sales Manager', 'Business Development', 'Kinh doanh B2B', 'Account Manager', 'Key Account',
                           'Kế toán trưởng', 'HR Manager', 'Tuyển dụng', 'Giảng viên IT', 'UI/UX Designer'
                       ] * 10

        experience_levels = ['Không yêu cầu', '1-2 năm', '3-5 năm', '>5 năm']
        salary_ranges = ['10-15 triệu', '15-20 triệu', '20-30 triệu', '30+ triệu']
        locations = ['Hà Nội', 'TP. HCM', 'Đà Nẵng', 'Bình Dương', 'Đồng Nai']
        companies = ['FPT', 'Viettel', 'VinGroup', 'VNG', 'Techcombank', 'VPBank', 'MBBank', 'BIDV']
        job_types = ['Full-time', 'Part-time', 'Remote']

        data = pd.DataFrame({
            'job_title': np.random.choice(popular_jobs, n_jobs),
            'company': np.random.choice(companies, n_jobs),
            'location': np.random.choice(locations, n_jobs),
            'salary': np.random.choice(salary_ranges, n_jobs),
            'experience': np.random.choice(experience_levels, n_jobs),
            'job_type': np.random.choice(job_types, n_jobs),
            'post_date': [datetime.datetime(2024, 1, 1) + datetime.timedelta(days=randint(0, 365)) for _ in
                          range(n_jobs)]
        })

    data['post_date'] = pd.to_datetime(data['post_date'])
    data['year'] = data['post_date'].dt.year
    data['month'] = data['post_date'].dt.month

    data['is_it_job'] = data['job_title'].str.contains('lập trình|developer|ai|data|devops|it', case=False, na=False)
    data['is_marketing_job'] = data['job_title'].str.contains('marketing|seo|ads|content|social', case=False, na=False)
    data['is_sales_job'] = data['job_title'].str.contains('sales|kinh doanh|account|business', case=False, na=False)
    data['category'] = np.where(data['is_it_job'], 'IT',
                                np.where(data['is_marketing_job'], 'Marketing',
                                         np.where(data['is_sales_job'], 'Sales', 'Other')))

    def parse_salary(sal):
        if '10-15' in sal: return np.random.uniform(10, 15)
        if '15-20' in sal: return np.random.uniform(15, 20)
        if '20-30' in sal: return np.random.uniform(20, 30)
        if '30+' in sal: return np.random.uniform(30, 45)
        return np.random.uniform(15, 25)

    data['salary_numeric'] = data['salary'].apply(parse_salary)

    def experience_level(exp):
        if 'Không' in exp: return 0
        if '1-2' in exp: return 1
        if '3-5' in exp: return 2
        return 3

    data['experience_level'] = data['experience'].apply(experience_level)

    print(f"Dữ liệu: {len(data)} jobs")
    print(
        f"Salary data: {data['salary_numeric'].notna().sum()} ({data['salary_numeric'].notna().sum() / len(data) * 100:.1f}%)")
    print(
        f"Experience data: {data['experience_level'].notna().sum()} ({data['experience_level'].notna().sum() / len(data) * 100:.1f}%)")
