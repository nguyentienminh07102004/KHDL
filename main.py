import os.path

import pandas as pd

from ConvertDataToVisualization import visualize_salary_distribution, visualize_job_trends, \
    visualize_experience_vs_salary, visualize_data, visualize_all, visualize_detailed, visualize_correlation, \
    visualize_wordcloud, visualize_network, visualize_location_distribution
from CrawlData import scrape_topcv_jobs
from HandleData import handle_data_before_visualization
from VisualizationData import visualization_data_html
if not os.path.exists('topcv_jobs_data.csv'):
    url = 'https://www.topcv.vn/viec-lam'
    data = scrape_topcv_jobs(url, max_pages=5)
    handle_data_before_visualization(data)
    data.to_csv('topcv_jobs_data.csv', index=False)

data = pd.read_csv('topcv_jobs_data.csv')
total_jobs = len(data)
top_category = data['category'].value_counts().index[0]
top_category_count = data['category'].value_counts().iloc[0]
top_location = data['location'].value_counts().index[0]
top_location_count = data['location'].value_counts().iloc[0]
avg_salary = data['salary_numeric'].mean()
bar_json = visualize_salary_distribution(data)
line_json = visualize_job_trends(data)
scatter_json = visualize_experience_vs_salary(data)
dist_plot_b64 = visualize_data(data)
line_plot_b64 = visualize_all(data)
scatter_plot_b64 = visualize_detailed(data)
heatmap_b64 = visualize_correlation(data)
wordcloud_b64 = visualize_wordcloud(data)
network_b64 = visualize_network(data)
map_b64 = visualize_location_distribution(data)

html_content = visualization_data_html(total_jobs, top_category, top_category_count, top_location, top_location_count, avg_salary, dist_plot_b64, heatmap_b64, wordcloud_b64, network_b64, map_b64, bar_json, line_json, scatter_json)
with open('topcv_jobs_analysis.html', 'w', encoding='utf-8') as f:
    f.write(html_content)