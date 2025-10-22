def visualization_data_html(total_jobs, top_category, top_category_count, top_location, top_location_count, avg_salary, dist_plot_b64, heatmap_b64, wordcloud_b64, network_b64, map_b64, bar_json, line_json, scatter_json):
    css_style = """
        <style>
            body { background-color: #f8f9fa; font-family: 'Segoe UI', Tahoma, sans-serif; }
            .container { max-width: 1200px; }
            .section-title { margin: 40px 0 20px 0; color: #343a40; border-bottom: 2px solid #007bff; padding-bottom: 10px; }
            .img-fluid { max-width: 100%; height: auto; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); margin-bottom: 20px; }
            .stats-card { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 15px; padding: 20px; margin-bottom: 20px; }
            .metric-card { background: white; border-radius: 10px; padding: 15px; margin: 5px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); color: #343a40; }
            .interactive-chart { border: 1px solid #e2e8f0; border-radius: 8px; margin-bottom: 20px; }
        </style>
        """

    return f"""
    <!DOCTYPE html>
    <html lang="vi">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Phân Tích Việc Làm TopCV</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
        {css_style}
    </head>
    <body>
        <div class="container">
            <div class="text-center my-5">
                <h1 class="display-4">Phân Tích Việc Làm TopCV</h1>
                <p class="lead">Phân tích {total_jobs} vị trí việc làm</p>
            </div>
            
            <div class="row">
                <div class="col-12">
                    <div class="stats-card">
                        <h3 class="text-center mb-4">Tóm Tắt</h3>
                        <div class="row text-center">
                            <div class="col-md-3"><div class="metric-card"><strong>{total_jobs}</strong><br><small>Tổng Jobs</small></div></div>
                            <div class="col-md-3"><div class="metric-card"><strong>{top_category}</strong><br><small>Top Ngành ({top_category_count})</small></div></div>
                            <div class="col-md-3"><div class="metric-card"><strong>{top_location}</strong><br><small>Top Địa Điểm ({top_location_count})</small></div></div>
                            <div class="col-md-3"><div class="metric-card"><strong>{avg_salary:.1f}</strong><br><small>Lương TB (triệu)</small></div></div>
                        </div>
                    </div>
                </div>
            </div>
    
            <div class="row"><div class="col-12"><h2 class="section-title">1. Lương Theo Địa Điểm & Ngành</h2><div id="bar-chart" class="interactive-chart"></div></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">2. Xu Hướng Theo Tháng</h2><div id="line-chart" class="interactive-chart"></div></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">3. Kinh Nghiệm vs Lương</h2><div id="scatter-chart" class="interactive-chart"></div></div></div>
            
            <div class="row"><div class="col-12"><h2 class="section-title">4. Phân Bố Lương</h2><img src="data:image/png;base64,{dist_plot_b64}" class="img-fluid"></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">5. Tương Quan</h2><img src="data:image/png;base64,{heatmap_b64}" class="img-fluid"></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">6. WordCloud</h2><img src="data:image/png;base64,{wordcloud_b64}" class="img-fluid"></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">7. Mạng Ngành Nghề</h2><img src="data:image/png;base64,{network_b64}" class="img-fluid"></div></div>
            <div class="row"><div class="col-12"><h2 class="section-title">8. Phân Bố Địa Điểm</h2><img src="data:image/png;base64,{map_b64}" class="img-fluid"></div></div>
            
            <div class="row mt-5">
                <div class="col-12 text-center">
                    <div class="card p-4 bg-light">
                        <h5>Hoàn thành phân tích {total_jobs} jobs!</h5>
                        <a href="topcv_jobs_data.csv" class="btn btn-success me-2" download>Download CSV</a>
                        <button class="btn btn-primary" onclick="window.print()">In Báo Cáo</button>
                    </div>
                </div>
            </div>
        </div>
    
        <script>
            var barData = {bar_json};
            var lineData = {line_json};
            var scatterData = {scatter_json};
            Plotly.newPlot('bar-chart', barData.data, barData.layout);
            Plotly.newPlot('line-chart', lineData.data, lineData.layout);
            Plotly.newPlot('scatter-chart', scatterData.data, scatterData.layout);
        </script>
    </body>
    </html>
    """