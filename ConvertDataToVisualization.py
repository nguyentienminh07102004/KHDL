import pandas as pd
import plotly.express as px
import seaborn as sns
import numpy as np
import scipy.stats as stats
import networkx as nx
from matplotlib import pyplot as plt
from wordcloud import WordCloud

from util import plot_to_base64


def visualize_salary_distribution(data):
    fig_bar = px.bar(
        data,
        x='location', y='salary_numeric', color='category',
        title='Phân Bố Lương Theo Địa Điểm & Ngành',
        labels={'salary_numeric': 'Lương (triệu VND)', 'location': 'Địa Điểm'},
        hover_data=['company', 'job_type'],
        height=500
    )
    return fig_bar.to_json()


def visualize_job_trends(data):
    monthly_data = data.groupby(['month', 'category']).size().reset_index(name='count')
    monthly_data['month_name'] = monthly_data['month'].apply(
        lambda x: pd.date_range(start='2024-01', periods=12, freq='ME')[x - 1].strftime('%b'))
    fig_line = px.line(
        monthly_data, x='month_name', y='count', color='category',
        title='Xu Hướng Tuyển Dụng Theo Tháng',
        labels={'count': 'Số Jobs', 'month_name': 'Tháng'},
        markers=True, height=500
    )
    return fig_line.to_json()

def visualize_experience_vs_salary(data):
    fig_scatter = px.scatter(
        data,
        x='experience_level', y='salary_numeric', color='category',
        size='salary_numeric', hover_name='job_title',
        hover_data=['location', 'company', 'salary', 'experience'],
        title='Kinh Nghiệm vs Mức Lương',
        labels={'experience_level': 'Kinh Nghiệm (0-3)', 'salary_numeric': 'Lương (triệu VND)'},
        category_orders={'experience_level': [0, 1, 2, 3]},
        height=500
    )
    return fig_scatter.to_json()

def visualize_data(data):
    fig1, axes = plt.subplots(1, 2, figsize=(12, 5))
    sns.boxplot(data=data, x='category', y='salary_numeric', ax=axes[0])
    axes[0].set_title('Lương Theo Ngành')
    sns.boxplot(data=data, x='location', y='salary_numeric', ax=axes[1])
    axes[1].set_title('Lương Theo Địa Điểm')
    plt.tight_layout()
    return plot_to_base64(fig1)

def visualize_all(data):
    fig2, ax = plt.subplots(figsize=(12, 6))
    pivot_data = data.groupby(['month', 'category']).size().unstack(fill_value=0)
    for month in range(1, 13):
        if month not in pivot_data.index:
            pivot_data.loc[month] = 0
    pivot_data = pivot_data.reindex(range(1, 13)).fillna(0)

    for cat in pivot_data.columns:
        ax.plot(range(1, 13), pivot_data[cat], marker='o', linewidth=2, label=cat)
    ax.set_title('Xu Hướng Tuyển Dụng')
    ax.set_xlabel('Tháng')
    ax.set_ylabel('Số Jobs')
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(['T1', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'T8', 'T9', 'T10', 'T11', 'T12'])
    ax.legend()
    ax.grid(True, alpha=0.3)
    return plot_to_base64(fig2)

def visualize_detailed(data):
    fig3, axes = plt.subplots(2, 2, figsize=(12, 10))
    categories = sorted(data['category'].unique())
    for i, cat in enumerate(categories):
        row, col = i // 2, i % 2
        cat_data = data[data['category'] == cat]
        axes[row, col].scatter(cat_data['experience_level'], cat_data['salary_numeric'],
                               c='blue', alpha=0.7, s=60)
        if len(cat_data) > 1:
            slope, _, r_value, _, _ = stats.linregress(cat_data['experience_level'], cat_data['salary_numeric'])
            line_x = np.array([0, 3])
            line_y = slope * line_x + cat_data['salary_numeric'].mean()
            axes[row, col].plot(line_x, line_y, 'r--', label=f'R²={r_value ** 2:.2f}')
        axes[row, col].set_title(f'{cat} (n={len(cat_data)})')
        axes[row, col].set_xlabel('Kinh Nghiệm')
        axes[row, col].set_ylabel('Lương')
        axes[row, col].legend()
    plt.tight_layout()
    return plot_to_base64(fig3)

def visualize_correlation(data):
    fig4, ax = plt.subplots(figsize=(8, 6))
    corr_data = data[['salary_numeric', 'experience_level']].corr()
    sns.heatmap(corr_data, annot=True, cmap='coolwarm', fmt='.2f', linewidths=0.5, ax=ax)
    ax.set_title('Tương Quan Lương & Kinh Nghiệm')
    return plot_to_base64(fig4)

def visualize_wordcloud(data):
    text = ' '.join(data['job_title'].dropna())
    wordcloud = WordCloud(width=1000, height=500, background_color='white',
                          stopwords={'nhân', 'viên', 'trưởng', 'giám', 'đốc'}).generate(text)
    fig5 = plt.figure(figsize=(12, 6))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title('WordCloud Job Titles')
    return plot_to_base64(fig5)

def visualize_network(data):
    G = nx.Graph()
    for cat in data['category'].unique():
        G.add_node(cat, size=data['category'].value_counts()[cat])
    for loc in data['location'].unique():
        sub_df = data[data['location'] == loc]
        cats = sub_df['category'].value_counts()
        for cat1 in cats.index:
            for cat2 in cats.index:
                if cat1 != cat2:
                    G.add_edge(cat1, cat2, weight=min(cats[cat1], cats[cat2]))
    pos = nx.spring_layout(G, k=2, iterations=50)
    node_sizes = [G.nodes[n]['size'] * 100 for n in G.nodes]
    fig6, ax = plt.subplots(figsize=(10, 8))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=node_sizes,
            edge_color='gray', width=1, font_size=10, ax=ax)
    ax.set_title('Mạng Ngành Nghề')
    return plot_to_base64(fig6)

def visualize_location_distribution(data):
    location_counts = data['location'].value_counts()
    fig7, ax = plt.subplots(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    bars = ax.bar(location_counts.index, location_counts.values, color=colors[:len(location_counts)])
    ax.set_title('Phân Bố Jobs Theo Địa Điểm')
    ax.set_ylabel('Số Jobs')
    ax.tick_params(axis='x', rotation=45)
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width() / 2., height + 0.5, f'{int(height)}', ha='center', va='bottom')
    plt.tight_layout()
    return plot_to_base64(fig7)
