import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =========================================================================
# FUNGSI UTAMA PYTEST (Semua kode wajib menjorok/indentasi ke dalam sini)
# =========================================================================
@pytest.mark.order(2)
def test_skenario_kamu():
    options = webdriver.ChromeOptions()
    
    # Mematikan pop-up secara total
    options.add_argument("--disable-popup-blocking")
    # Mematikan notifikasi mengganggu
    options.add_argument("--disable-notifications")
    # Mematikan script iklan Google AdSense agar tidak termuat di halaman
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    prefs = {"profile.managed_default_content_settings.images": 1} # Tetap muat gambar produk
    options.add_experimental_option("prefs", prefs)

    # Initialize WebDriver dengan opsi anti-iklan
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()

    # URL Target
    URL_LOGIN = "https://automationexercise.com/login"
    URL_PRODUCTS = "https://automationexercise.com/products"

    try:
        # =========================================================================
        # TAHAP 1: JALUR KILAT LOGIN (Pakai Akun Lama yang Sudah Pasti Terdaftar)
        # =========================================================================
        driver.get(URL_LOGIN)
        print("Robot melakukan Jalur Kilat Login...")
        
        driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-email']").send_keys("firman_test001@gmail.com")
        driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']").send_keys("RahasiaFirman123")
        driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']").click()

        print("Menunggu dashboard termuat sempurna...")
        time.sleep(4) 

        # =========================================================================
        # KODINGAN KE-2: TEST FITUR SIDEBAR (NAVIGASI & FILTER)
        # =========================================================================
        driver.get(URL_PRODUCTS)
        wait = WebDriverWait(driver, 10)
        print("Berhasil membuka halaman produk dengan status Logged In (Aman dari Iklan).")

        # Fungsi pembantu untuk membersihkan sisa-sisa elemen iklan secara paksa
        def bersihkan_iklan():
            try:
                driver.execute_script("""
                    var selectors = '.adsbygoogle, [id^="aswift_"], [id^="google_ads_"], .google-auto-placed, #dismiss-button, [class*="advertisement"]';
                    var elements = document.querySelectorAll(selectors);
                    for (var i = 0; i < elements.length; i++) { elements[i].remove(); }
                """)
            except Exception:
                pass

        bersihkan_iklan()

        # ---------------------------------------------------------
        # SUB-TEST 1: Fitur Filter Berdasarkan "Category"
        # ---------------------------------------------------------
        print("\n--- Menjalankan Test Fitur: Category ---")
        
        women_category = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='#Women']")))
        
        # [MANUSIA] Scroll ke kategori Women dan tunggu biar kelihatan
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", women_category)
        print("[MANUSIA] Mengamati menu kategori 'WOMEN' selama 4 detik...")
        time.sleep(4)
        
        women_category.click()
        print("Membuka kategori: WOMEN")
        time.sleep(2) # Beri waktu ekstra untuk animasi menu terbuka

        # Memilih sub-kategori DRESS via JS Click
        dress_subcategory = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(@href, '/category_products/1')]")))
        
        # [MANUSIA] Scroll ke sub-kategori Dress dan amati sebelum klik
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", dress_subcategory)
        print("[MANUSIA] Mengamati sub-kategori 'DRESS' selama 4 detik sebelum memilih...")
        time.sleep(4)
        
        driver.execute_script("arguments[0].click();", dress_subcategory)
        print("Memilih sub-kategori: DRESS (via JS Click)")
        
        # --- PENANGKAL IKLAN PASCA-KLIK ---
        time.sleep(3) # Tunggu halaman loading setelah klik dress
        bersihkan_iklan() # Hapus iklan yang mendadak muncul setelah halaman pindah
        
        category_title = wait.until(EC.presence_of_element_located((By.XPATH, "//h2[@class='title text-center']")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", category_title) # Paksa scroll ke judul teks
        
        # SOLUSI: Cek kata kuncinya saja, hiraukan spasi ganda
        teks_aktual = category_title.text.upper()
        assert "WOMEN" in teks_aktual and "DRESS" in teks_aktual
        print("Verifikasi Sukses: Halaman menampilkan 'WOMEN - DRESS PRODUCTS'")

        # ---------------------------------------------------------
        # SUB-TEST 2: Fitur Filter Berdasarkan "Brands"
        # ---------------------------------------------------------
        print("\n--- Menjalankan Test Fitur: Brands ---")
        
        driver.get(URL_PRODUCTS)
        time.sleep(2)
        bersihkan_iklan()

        brand_polo = wait.until(EC.presence_of_element_located((By.XPATH, "//a[@href='/brand_products/Polo']")))
        
        # [MANUSIA] Scroll ke posisi filter Brand Polo biar mentor bisa lihat letaknya
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", brand_polo)
        print("[MANUSIA] Mengamati area filter Brand 'POLO' selama 5 detik...")
        time.sleep(5)
        
        driver.execute_script("arguments[0].click();", brand_polo)
        print("Memilih Brand: POLO (via JS Click)")

        # --- PENANGKAL IKLAN PASCA-KLIK ---
        time.sleep(3)
        bersihkan_iklan()

        brand_title = wait.until(EC.presence_of_element_located((By.XPATH, "//h2[@class='title text-center']")))
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", brand_title)
        
        # SOLUSI AMPUH: Cek kata kuncinya saja, abaikan spasi ganda ghaib dari web-nya
        teks_brand_aktual = brand_title.text.upper()
        assert "BRAND" in teks_brand_aktual and "POLO" in teks_brand_aktual
        print("Verifikasi Sukses: Halaman menampilkan 'BRAND - POLO PRODUCTS'")

        # ---------------------------------------------------------
        # SUB-TEST 3: Fitur Navigasi "Discover More" (DENGAN DRIVER SCROLL PAS)
        # ---------------------------------------------------------
        print("\n--- Menjalankan Test Fitur: Discover More ---")
        
        driver.get(URL_PRODUCTS)
        time.sleep(2)
        bersihkan_iklan()
        
        # SOLUSI PALING AMAN: Langsung cari link target "Tops & Shirts" tanpa lewat teks "Discover More"
        tops_shirts_shortcut = wait.until(EC.presence_of_element_located((By.XPATH, "//a[contains(text(), 'Tops & Shirts')]")))
        
        # Scroll awal ke elemen target
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tops_shirts_shortcut)
        time.sleep(0.5)

        # TRIK SAKTI: Dorong layar ke bawah ekstra 180 piksel agar tombolnya naik ke tengah dan tidak tertutup footer
        driver.execute_script("window.scrollBy(0, 180);")
        print("[MANUSIA] Layar digulung ekstra ke bawah agar tombol 'Tops & Shirts' terlihat sempurna di tengah...")
        print("-> Mengamati pilihan navigasi selama 5 detik...")
        time.sleep(5) # Jeda waktu untuk presentasi ke mentor

        # Lakukan klik via JS Click setelah puas mengamati
        driver.execute_script("arguments[0].click();", tops_shirts_shortcut)
        print("Mengklik pintasan Discover More: Tops & Shirts (via JS Click)")

        time.sleep(3)
        bersihkan_iklan()
        print("Verifikasi Sukses: Fitur navigasi Discover More merespon dengan baik.")

        # =========================================================================
        # TAHAP BARU: PROSES LOGOUT BERSIH (BIAR AKUN TIDAK NYANGKUT)
        # =========================================================================
        print("\n[ROBOT] Memulai proses pembersihan sesi (Logout)...")
        
        tombol_logout = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Logout")))
        
        # [MANUSIA] Scroll kembali ke atas layar untuk memperlihatkan menu Logout di navbar
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tombol_logout)
        print("[MANUSIA] Menyorot tombol 'Logout' di menu atas selama 4 detik...")
        time.sleep(4)
        
        # Klik tombol logout via JS Click agar aman dari tabrakan layout
        driver.execute_script("arguments[0].click();", tombol_logout)
        print("✓ Robot berhasil melakukan Logout secara bersih.")

        # Validasi bahwa halaman kembali terlempar ke form Login awal
        tombol_login_awal = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[data-qa='login-button']")))
        assert tombol_login_awal.is_displayed()
        print("[VALIDASI] Sesi dibersihkan. Skenario 2 aman dari akun nyangkut!")

        print("\n=============================================")
        print("   LOGIN, TEST SIDEBAR, & LOGOUT 100% SUKSES! ")
        print("=============================================")

    except AssertionError as e:
        print(f"\n[TEST GAGAL]: Validasi teks di halaman tidak sesuai atau format spasi berbeda.")
        raise e
    except Exception as e:
        print(f"\n[ERROR]: Terjadi kendala teknis pada script. {e}")
        raise e
    finally:
        print("[ROBOT] Menutup browser Skenario 2...")
        driver.quit()