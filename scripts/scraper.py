from bs4 import BeautifulSoup
import requests
import pandas as pd

# Base URL con paginación
url = "https://books.toscrape.com/catalogue/page-{}.html"

# Listas para almacenar los datos
titulos, precios, stock = [], [], []

# Iterar todas las páginas
for page in range(1, 51):
    url = url.format(page)
    r = requests.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')
    
    # Extraer todos los libros 
    books = soup.find_all('article', class_='product_pod')
    
    for book in books:
        # Título
        titulos.append(book.h3.a['title'])
        
        # Precio (limpiar y convertir a float)
        price_text = book.find('p', class_='price_color').text
        price_value = float(price_text.replace('Â£', '').strip())
        precios.append(price_value)
        
        # Stock (extraer número de unidades disponibles si quieres)
        stock_text = book.find('p', class_='instock availability').get_text()
        stock_clean = stock_text.replace('\n','').strip()
        stock.append(stock_clean)

# Crear DataFrame
df = pd.DataFrame({
    'Titulo': titulos,
    'Precio': precios,
    'Stock': stock
})

# Guardar csv
df.to_csv('books.csv', index=False)


print(f"Total libros scrapeados: {len(df)}")

