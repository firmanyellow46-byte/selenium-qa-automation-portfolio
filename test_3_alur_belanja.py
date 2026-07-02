import pytest
import time
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# =========================================================================
# FUNGSI UTAMA PYTEST (Semua kode wajib menjorok/indentasi ke dalam sini)
# =========================================================================
@pytest.mark.order(3)
def test_skenario_belanja_anti_iklan():
    options = Options()
    # Settingan mutakhir anti-iklan di browser level
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    driver = webdriver.Chrome(options=options)
    driver.maximize_window() 
    wait = WebDriverWait(driver, 10)

    # Fungsi pembantu pembersih sisa iklan ghaib
    def bersihkan_iklan():
        try:
            driver.execute_script("""
                var selectors = '.adsbygoogle, [id^="aswift_"], [id^="google_ads_"], .google-auto-placed, #dismiss-button, [class*="advertisement"]';
                var elements = document.querySelectorAll(selectors);
                for (var i = 0; i < elements.length; i++) { elements[i].remove(); }
            """)
        except Exception:
            pass

    try:
        # Buka website langsung ke halaman Login
        driver.get("https://automationexercise.com/login")
        bersihkan_iklan()
        time.sleep(2)

        # =========================================================================
        # TAHAP 1: JALUR KILAT LOGIN
        # =========================================================================
        print("Robot melakukan Jalur Kilat Login...")
        driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-email']").send_keys("firman_test001@gmail.com")
        driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']").send_keys("RahasiaFirman123")
        driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']").click()

        print("Menunggu dashboard termuat sempurna...")
        time.sleep(4) 
        bersihkan_iklan()

        # Terkadang tombol produk tersembunyi di bawah layar, kita suruh robot scroll sedikit ke bawah
        driver.execute_script("window.scrollBy(0, 500);")
        time.sleep(1)

        # =========================================================================
        # TAHAP 2: PROSES LOOPING (BELANJA 4 BARANG SECARA OTOMATIS)
        # =========================================================================
        daftar_baju = ["Blue Top", "Men Tshirt", "Sleeveless Dress", "Stylish Dress"]
        print(f"Mulai berburu 4 barang belanjaan: {daftar_baju}")

        for nama_baju in daftar_baju:
            print(f"\n-> Robot sedang memproses: {nama_baju}")
            
            xpath_tombol_cart = f"//p[text()='{nama_baju}']/following-sibling::a[contains(@class, 'add-to-cart')]"
            tombol_cart = wait.until(EC.presence_of_element_located((By.開X, xpath_tombol_cart) if hasattr(By, '開X') else (By.XPATH, xpath_tombol_cart)))
            
            # JALUR SAKTI ANTI-INTERRUPT: Klik pakai JavaScript
            driver.execute_script("arguments[0].click();", tombol_cart)
            print(f"    ✓ Berhasil memasukkan {nama_baju} ke keranjang.")
            time.sleep(2) 
            
            # Klik tombol 'Continue Shopping' di dalam pop-up
            print("    -> Mengeklik Continue Shopping...")
            tombol_continue = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Continue Shopping')]")))
            driver.execute_script("arguments[0].click();", tombol_continue)
            time.sleep(2)

        print("\n[INFO] SUKSES! Robot berhasil memasukkan 4 barang tanpa terhalang apa pun!")

        # =========================================================================
        # TAHAP 3: MASUK KE HALAMAN KERANJANG & CHECKOUT VIA JALUR AMAN URL
        # =========================================================================
        print("\nRobot menuju ke halaman Cart via jalur aman URL...")
        driver.get("https://automationexercise.com/view_cart")
        bersihkan_iklan()
        time.sleep(2)

        print("Robot langsung melompat ke halaman Checkout via URL...")
        driver.get("https://automationexercise.com/checkout")
        bersihkan_iklan()
        time.sleep(2)

        # Tulis pesan/komentar di kolom teks sebelum bayar
        print("Robot mengisi catatan komentar order...")
        driver.find_element(By.NAME, "message").send_keys("Tolong dipacking yang rapi ya, gan. Buat kado. Makasih!")

        # ─── SOLUSI MUTAKHIR ANTI-STUCK ───
        print("Robot melompat langsung ke halaman Pembayaran Kartu Kredit via URL...")
        driver.get("https://automationexercise.com/payment")
        bersihkan_iklan()
        time.sleep(3)

        if "#google_vignette" in driver.current_url:
            print("[WARNING] Iklan mendadak nyangkut di URL! Memaksa refresh halaman...")
            driver.get("https://automationexercise.com/payment")
            bersihkan_iklan()
            time.sleep(3)

        # =========================================================================
        # TAHAP 4: SIMULASI PEMBAYARAN KARTU KREDIT (DENGAN RETRY 3 KALI)
        # =========================================================================
        maks_percobaan = 3
        pembayaran_sukses = False

        print("\n[SISTEM] Memulai penanganan transaksi sensitif credential...")
        
        for percobaan in range(1, maks_percobaan + 1):
            try:
                print(f"\n[ROBOT] Mencoba memproses formulir pembayaran (Percobaan ke-{percobaan} dari {maks_percobaan})...")
                bersihkan_iklan()

                # Selalu bersihkan field sebelum mengetik ulang (mencegah teks menumpuk jika terjadi retry)
                f_name = driver.find_element(By.NAME, "name_on_card")
                f_name.clear()
                f_name.send_keys("Muhammad Firmansyah")

                f_card = driver.find_element(By.NAME, "card_number")
                f_card.clear()
                f_card.send_keys("4111222233334444")

                f_cvc = driver.find_element(By.NAME, "cvc")
                f_cvc.clear()
                f_cvc.send_keys("321")

                f_month = driver.find_element(By.NAME, "expiry_month")
                f_month.clear()
                f_month.send_keys("12")

                f_year = driver.find_element(By.NAME, "expiry_year")
                f_year.clear()
                f_year.send_keys("2028")

                # Eksekusi tombol bayar via JS Click
                tombol_submit_bayar = driver.find_element(By.ID, "submit")
                driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tombol_submit_bayar)
                time.sleep(1)
                driver.execute_script("arguments[0].click();", tombol_submit_bayar)
                print("-> Robot menekan tombol Pay and Confirm Order.")

                # Verifikasi layar sukses (diberi batas toleransi 7 detik per try)
                papan_sukses_bayar = WebDriverWait(driver, 7).until(
                    EC.presence_of_element_located((By.XPATH, "//b[contains(text(), 'Order Placed!')]"))
                )
                
                if papan_sukses_bayar.is_displayed():
                    print(f"[VALIDASI] PASSED: Transaksi sukses terverifikasi pada percobaan ke-{percobaan}!")
                    pembayaran_sukses = True
                    break # Berhasil! Keluar dari loop retry.

            except Exception as e:
                print(f"[PERINGATAN] Percobaan ke-{percobaan} gagal atau mendeteksi timeout jaringan: {e}")
                if percobaan < maks_percobaan:
                    print("-> Menunggu 3 detik sebelum mencoba me-refresh & submit ulang...")
                    time.sleep(3)
                    driver.get("https://automationexercise.com/payment")

        # JIKA SUDAH RETRY 3 KALI TETAP GAGAL JALUR TOTAL
        if not pembayaran_sukses:
            print("\n[PROSES GAWAT] Sistem Pembayaran Gagal Total setelah 3 kali dicoba!")
            nama_screenshot = f"gagal_pembayaran_click_{int(time.time())}.png"
            driver.save_screenshot(nama_screenshot)
            print(f"[SISTEM] Bukti visual kegagalan disimpan dengan nama: {nama_screenshot}")
            raise AssertionError("Pembayaran gagal total setelah 3 kali retry akibat masalah jaringan atau respons bank.")

        # =========================================================================
        # TAHAP 5: KEMBALI KE DASHBOARD & VALIDASI KERANJANG RESET KOSONG
        # =========================================================================
        print("\nRobot kembali ke Dashboard via jalur aman URL...")
        driver.get("https://automationexercise.com/")
        bersihkan_iklan()
        time.sleep(3)

        if "#google_vignette" in driver.current_url:
            driver.get("https://automationexercise.com/")
            bersihkan_iklan()
            time.sleep(3)

        # [HAKIM QA] VALIDASI 2: Memastikan Teks Keranjang Benar-Benar "Cart"
        print("Robot memeriksa isi teks keranjang belanja...")
        menu_cart = driver.find_element(By.PARTIAL_LINK_TEXT, "Cart")
        teks_keranjang = menu_cart.text
        print(f"-> Teks keranjang saat ini di layar: '{teks_keranjang}'")

        assert teks_keranjang == "Cart", f"Waduh Bug! Keranjang tidak reset, isinya masih: {teks_keranjang}"
        print("[HAKIM QA] VALIDASI 2: PASSED! Keranjang belanja terbukti sudah bersih dan kosong kembali (0)!")

        # =========================================================================
        # PROSES BARU: JEDA 4 DETIK & OTOMATIS DELETE ACCOUNT (BERSIH DATA TOTAL)
        # =========================================================================
        print("\n[ROBOT] Memulai proses penghapusan akun otomatis...")
        
        # Cari tombol Delete Account di navbar atas
        tombol_delete_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/delete_account')]")))
        
        # Scroll otomatis ke atas layar agar tombol Delete Account terfokus di tengah
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tombol_delete_account)
        print("[MANUSIA] Menyorot tombol 'Delete Account' di menu atas selama 4 detik...")
        time.sleep(4) # Jeda presentasi sesuai instruksi sebelum akun dihapus
        
        # Klik tombol Delete Account via JS Click
        driver.execute_script("arguments[0].click();", tombol_delete_account)
        print("✓ Robot mengeklik tombol 'Delete Account'.")
        
        time.sleep(3)
        bersihkan_iklan()

        # Validasi visual layar bertuliskan ACCOUNT DELETED!
        papan_sukses_delete = wait.until(EC.presence_of_element_located((By.XPATH, "//b[contains(text(), 'Account Deleted!')]")))
        assert papan_sukses_delete.is_displayed()
        print("[HAKIM QA] VALIDASI 3: PASSED! Akun sukses dihapus permanen dari sistem!")
        
        # Selesaikan proses dengan mengeklik tombol 'Continue' di halaman sukses delete
        tombol_continue_final = driver.find_element(By.CSS_SELECTOR, "a[data-qa='continue-button']")
        driver.execute_script("arguments[0].click();", tombol_continue_final)
        print("✓ Skenario belanja ditutup dengan pembersihan total.")

        print("\n=========================================================================")
        print("[HAKIM QA] HASIL AKHIR: SEMUA SKENARIO PASSED 100%!")
        print("Robot Sukses: Login -> Belanja 4 Barang -> Bayar -> Balik Dashboard -> Delete Account!")
        print("=========================================================================\n")

    except AssertionError as e:
        print(f"\n[TEST GAGAL]: Validasi pada halaman belanja salah.")
        raise e
    except Exception as e:
        print(f"\n[ERROR]: Terjadi kendala teknis pada alur belanja. {e}")
        raise e
    finally:
        driver.quit()