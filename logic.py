import sqlite3

def init_db():
    """Veritabanını ve gerekli tabloyu oluşturur."""
    con = sqlite3.connect("sınavcım.db")
    cur = con.cursor()
    # image_51c3d3.png dosyasındaki yapıya göre 'calisim' sütununu ekliyoruz
    cur.execute("""CREATE TABLE IF NOT EXISTS ortaokul(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ders TEXT,
                calisim TEXT)""")
    con.commit()
    con.close()

def add_data(ders, calisim):
    """Veritabanına yeni ders ve çalışma/önem derecesi ekler."""
    con = sqlite3.connect("sınavcım.db")
    cur = con.cursor()
    cur.execute("INSERT INTO ortaokul(ders, calisim) VALUES (?, ?)", (ders, calisim))
    con.commit()
    con.close()

def select_data():
    """Botun kontrol yapabilmesi için tüm dersleri ve önem derecelerini çeker."""
    con = sqlite3.connect("sınavcım.db")
    cur = con.cursor()
    # bot.py içindeki karşılaştırma için hem ders hem calisim bilgisini alıyoruz
    cur.execute("SELECT ders, calisim FROM ortaokul")
    data = cur.fetchall()
    con.close()
    return data

if __name__ == "__main__":
    # Veritabanını başlatmak için dosyayı doğrudan çalıştırabilirsin
    init_db()
    print("Veritabanı başarıyla hazırlandı.")
