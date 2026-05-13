from app import app, db
from app import views
from app.models import Category, Movie, User

# ========== РЕГИСТРАЦИЯ ВСЕХ МАРШРУТОВ ==========

# Главные страницы
app.add_url_rule('/', view_func=views.index)
app.add_url_rule('/movie/<int:movie_id>', view_func=views.movie_detail, methods=['POST', 'GET'])
app.add_url_rule('/search', view_func=views.movie_search)

# Админ панель - Категории
app.add_url_rule('/admin/category/create', view_func=views.admin_category_create, methods=['POST', 'GET'])
app.add_url_rule('/admin/category/list', view_func=views.admin_category_list)
app.add_url_rule('/admin/category/<int:category_id>/update', view_func=views.admin_category_update, methods=['POST', 'GET'])
app.add_url_rule('/admin/category/<int:category_id>/delete', view_func=views.admin_category_delete, methods=['POST', 'GET'])

# Админ панель - Фильмы
app.add_url_rule('/admin/movie/create', view_func=views.admin_movie_create, methods=['POST', 'GET'])
app.add_url_rule('/admin/movie/list', view_func=views.admin_movie_list)
app.add_url_rule('/admin/movie/<int:movie_id>/update', view_func=views.admin_movie_update, methods=['POST', 'GET'])
app.add_url_rule('/admin/movie/<int:movie_id>/delete', view_func=views.admin_movie_delete, methods=['POST', 'GET'])

# Аккаунт
app.add_url_rule('/account/register', view_func=views.user_register, methods=['POST', 'GET'])
app.add_url_rule('/account/login', view_func=views.user_login, methods=['POST', 'GET'])
app.add_url_rule('/account/logout', view_func=views.user_logout)

# API для получения фильмов (нужен для карусели и фильтрации)

# ========== ЗАПУСК ==========

if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Создаем базу данных если её нет
        print("База данных готова!")
        print("Доступные страницы:")
        print("  - http://127.0.0.1:5002/")
        print("  - http://127.0.0.1:5002/account/register")
        print("  - http://127.0.0.1:5002/account/login")
        print("  - http://127.0.0.1:5002/admin/movie/list")
        print("  - http://127.0.0.1:5002/admin/category/list")
    app.run(debug=True, port=5002)
