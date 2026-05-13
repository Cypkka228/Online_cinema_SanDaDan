from app import app, db
from app.models import Category, Movie

# Список фильмов для добавления
movies_data = [
    {
        "name": "Властелин колец: Братство кольца",
        "slug": "vlastelin-kolec-1",
        "description": "Сказание о хранителе кольца, отправившемся в опасное путешествие, чтобы уничтожить artefact зла и спасти Средиземье от тьмы Саурона.",
        "year": 2001,
        "category_name": "Фэнтези",
        "image": "movie_files/vlastelin-kolec-1/poster.jpg",
        "video": "movie_files/vlastelin-kolec-1/movie.mp4"
    },
    {
        "name": "Властелин колец: Две крепости",
        "slug": "vlastelin-kolec-2",
        "description": "Братство распадается, но Фродо и Сэм продолжают путь к Мордору, а Арагорн, Леголас и Гимли защищают народ Рохана от армии Сарумана.",
        "year": 2002,
        "category_name": "Фэнтези",
        "image": "movie_files/vlastelin-kolec-2/poster.jpg",
        "video": "movie_files/vlastelin-kolec-2/movie.mp4"
    },
    {
        "name": "Властелин колец: Возвращение короля",
        "slug": "vlastelin-kolec-3",
        "description": "Войска Саурона осаждают Минас-Тирит. Фродо и Сэм на подходе к Роковой горе. Решающая битва за Средиземье начинается.",
        "year": 2003,
        "category_name": "Фэнтези",
        "image": "movie_files/vlastelin-kolec-3/poster.jpg",
        "video": "movie_files/vlastelin-kolec-3/movie.mp4"
    },
    {
        "name": "Матрица",
        "slug": "matrix",
        "description": "Программист Томас Андерсон узнаёт, что реальность — это иллюзия, созданная машинами. Он становится Избранным, чтобы освободить человечество.",
        "year": 1999,
        "category_name": "Фантастика",
        "image": "movie_files/matrix/poster.jpg",
        "video": "movie_files/matrix/movie.mp4"
    },
    {
        "name": "Начало (Inception)",
        "slug": "inception",
        "description": "Вор, специализирующийся на краже идей через сны, получает задание внедрить мысль в сознание наследника крупной корпорации.",
        "year": 2010,
        "category_name": "Фантастика",
        "image": "movie_files/inception/poster.jpg",
        "video": "movie_files/inception/movie.mp4"
    },
    {
        "name": "Зеленая миля",
        "slug": "green-mile",
        "description": "В тюремном блоке смертников появляется огромный заключенный с необычным даром. История о чуде, справедливости и человечности.",
        "year": 1999,
        "category_name": "Драма",
        "image": "movie_files/green-mile/poster.jpg",
        "video": "movie_files/green-mile/movie.mp4"
    },
    {
        "name": "Форрест Гамп",
        "slug": "forrest-gump",
        "description": "Простодушный парень из Алабамы становится свидетелем важнейших событий XX века и влияет на них.",
        "year": 1994,
        "category_name": "Драма",
        "image": "movie_files/forrest-gump/poster.jpg",
        "video": "movie_files/forrest-gump/movie.mp4"
    },
    {
        "name": "Побег из Шоушенка",
        "slug": "shawshank",
        "description": "Успешный банкир осужден за убийство жены. В тюрьме он не теряет надежды и готовит побег 20 лет.",
        "year": 1994,
        "category_name": "Драма",
        "image": "movie_files/shawshank/poster.jpg",
        "video": "movie_files/shawshank/movie.mp4"
    }
]

def add_movies():
    with app.app_context():
        # Сначала добавим жанры (категории), если их нет
        categories_to_add = set()
        for movie in movies_data:
            categories_to_add.add(movie['category_name'])
        
        category_objects = {}
        for cat_name in categories_to_add:
            category = Category.query.filter_by(name=cat_name).first()
            if not category:
                category = Category(name=cat_name, description=f"Фильмы в жанре {cat_name}")
                db.session.add(category)
                db.session.commit()
                print(f"✅ Добавлен жанр: {cat_name}")
            category_objects[cat_name] = category
        
        # Добавляем фильмы
        for movie_data in movies_data:
            # Проверяем, есть ли уже такой фильм
            existing_movie = Movie.query.filter_by(slug=movie_data['slug']).first()
            if existing_movie:
                print(f"⚠️ Фильм '{movie_data['name']}' уже есть в базе, пропускаем")
                continue
            
            # Создаём фильм
            movie = Movie(
                slug=movie_data['slug'],
                name=movie_data['name'],
                description=movie_data['description'],
                year=movie_data['year'],
                category_id=category_objects[movie_data['category_name']].id,
                image=movie_data['image'],
                video=movie_data['video']
            )
            db.session.add(movie)
            print(f"➕ Добавлен фильм: {movie_data['name']}")
        
        db.session.commit()
        print("\n🎉 ВСЕ ФИЛЬМЫ УСПЕШНО ДОБАВЛЕНЫ!")

if __name__ == '__main__':
    add_movies()
