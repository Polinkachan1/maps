from flask import *
from geo import *

app = Flask(__name__)

ALL_NEWS = [
    {
        "id": 1,
        "title": "«Над нами многие подсмеивались» 95 лет назад родился советский физик, получивший Нобелевскую премию. Какой была его жизнь?",
        "url": "https://lenta.ru/articles/2024/12/13/alferov/",
        "place": "Санкт-Петербург, ЛЭТИ",
        "latitude": None,   # Заполнится при первом запуске
        "longitude": None,
        "city": None,
        "region": None,
        "country": None,
        "date": "2024-12-13"
    },
    {
        "id": 2,
        "title": "Пожар в центре Москвы",
        "url": "https://example.com/news2",
        "place": "Москва, Тверская улица, 10",
        "latitude": None,
        "longitude": None,
        "city": None,
        "region": None,
        "country": None,
        "date": "2024-01-15"
    },
    {
        "id": 3,
        "title": "Авария на трассе М-5",
        "url": "https://example.com/news3",
        "place": "Екатеринбург, Сибирский тракт, 25",
        "latitude": None,
        "longitude": None,
        "city": None,
        "region": None,
        "country": None,
        "date": "2024-01-16"
    }
]


def init_news():
    for news in ALL_NEWS:
        lat, lon = get_coords(news['place'])
        news['latitude'] = lat
        news['longitude'] = lon


@app.route('/')
def index():
    generate_map(ALL_NEWS)
    return render_template("website.html", news_list=ALL_NEWS, selected_news_id=None)


@app.route('/search', methods=['POST'])
def search():
    query = request.form.get('query', '').lower()

    if not query:
        filtered_news = ALL_NEWS
    else:
        filtered_news = [
            news for news in ALL_NEWS
            if query in news['title'].lower() or query in news['place'].lower()
        ]

    generate_map(filtered_news)
    return render_template("website.html", news_list=filtered_news, search_query=query, selected_news_id=None)  # ← добавь selected_news_id=None


@app.route('/news/<int:news_id>')
def show_news(news_id):
    selected_news = None
    for news in ALL_NEWS:
        if news['id'] == news_id:
            selected_news = news
            break

    if selected_news:
        generate_map(ALL_NEWS, selected_news_id=news_id)
        return render_template("website.html", news_list=ALL_NEWS, selected_news_id=news_id)
    else:
        return redirect(url_for('website'))


if __name__ == '__main__':
    init_news()
    app.run(debug=True)