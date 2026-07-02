import pytest
import time
import os
import urllib.request
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.order(1)
def test_skenario_registrasi_dan_login():
    
    # ─── TAHAP 0: UNDUH & PASANG ADBLOCKER (UBLOCK ORIGIN) SECARA OTOMATIS ───
    dir_ekstensi = os.path.join(os.path.expanduser("~"), "AutomationAdblock")
    if not os.path.exists(dir_ekstensi):
        os.makedirs(dir_ekstensi)
    
    path_crx = os.path.join(dir_ekstensi, "ublock_origin.crx")
    pakai_ekstensi = False
    
    if not os.path.exists(path_crx):
        print("[SISTEM] Mengunduh amunisi AdBlocker untuk mematikan semua iklan...")
        url_crx = "https://clients2.google.com/service/update2/crx?response=redirect&os=win&arch=x64&os_arch=x86_64&nacl_arch=x86-64&prod=chromecrx&prodchannel=&prodversion=110.0.5481.100&acceptformat=crx3&x=id%3Dcjpalhdlnbpafiamejdnhcphjbkeiagm%26uc"
        
        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        req = urllib.request.Request(url_crx, headers=headers)
        
        try:
            with urllib.request.urlopen(req, timeout=10) as response, open(path_crx, 'wb') as out_file:
                out_file.write(response.read())
            print("[SISTEM] Amunisi AdBlocker berhasil dipersiapkan.")
            pakai_ekstensi = True
        except Exception as e:
            print(f"[SISTEM] Gagal mengunduh ekstensi: {e}. Menjalankan browser tanpa ekstensi...")
            pakai_ekstensi = False
    else:
        print("[SISTEM] Amunisi AdBlocker sudah ada di lokal.")
        pakai_ekstensi = True

    # ─── TAHAP 1: KONFIGURASI CHROME GABUNGAN ───
    options = Options()
    if pakai_ekstensi and os.path.exists(path_crx):
        options.add_extension(path_crx)
        
    options.add_argument("--disable-popup-blocking")
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-blink-features=AutomationControlled")
    
    driver = webdriver.Chrome(options=options)
    driver.maximize_window() 
    wait = WebDriverWait(driver, 15)

    if pakai_ekstensi:
        time.sleep(3)

    # ─── TAHAP 2: FUNGSI SAPU BERSIH SISA ELEMEN VIA JAVASCRIPT ───
    def hancurkan_sisa_iklan():
        try:
            driver.execute_script("""
                var selectors = '.adsbygoogle, [id^="aswift_"], [id^="google_ads_"], .google-auto-placed, #dismiss-button, [class*="advertisement"], iframe, #google_vignette';
                var elements = document.querySelectorAll(selectors);
                for (var i = 0; i < elements.length; i++) { elements[i].remove(); }
                document.body.style.overflow = 'auto';
            """)
        except Exception:
            pass

    try:
        # STEP 1: Buka Website Target
        driver.get("https://automationexercise.com/")
        hancurkan_sisa_iklan()
        print("[ROBOT] Website berhasil dibuka.")

        # STEP 2: Masuk Halaman Signup / Login
        tombol_signlogin = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Signup / Login")))
        hancurkan_sisa_iklan()
        driver.execute_script("arguments[0].click();", tombol_signlogin)
        
        time.sleep(1)
        hancurkan_sisa_iklan()

        # KUNCI MATI EMAIL & PASSWORD (TIDAK BOLEH ADA EMAIL LAIN)
        email_tetap = "firman_test001@gmail.com"
        password_tetap = "RahasiaFirman123"

        # ─── STRATEGI UTAMA: COBA LOGIN DULU LANGSUNG ───
        print(f"[ROBOT] Mencoba login langsung menggunakan: {email_tetap}")
        
        input_email_login = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[data-qa='login-email']")))
        input_email_login.clear()
        input_email_login.send_keys(email_tetap)
        driver.find_element(By.CSS_SELECTOR, "input[data-qa='login-password']").send_keys(password_tetap)
        
        tombol_login = driver.find_element(By.CSS_SELECTOR, "button[data-qa='login-button']")
        hancurkan_sisa_iklan()
        driver.execute_script("arguments[0].click();", tombol_login)
        
        time.sleep(2)
        hancurkan_sisa_iklan()

        # Cek apakah ada pesan eror karena akun belum terdaftar sama sekali di database web
        eror_login = driver.find_elements(By.XPATH, "//p[contains(text(), 'Your email or password is incorrect!')]")

        if len(eror_login) > 0 and eror_login[0].is_displayed():
            # JALUR REGISTRASI BARU (Hanya jalan kalau web habis di-reset)
            print(f"[INFO] Akun {email_tetap} belum terdaftar. Membuka jalur pendaftaran baru...")
            
            # ISI FORM SIGNUP DI SEBELAH KANAN LAYAR (DIPAKSA MANUAL BIAR VALID)
            input_nama_signup = driver.find_element(By.NAME, "name")
            input_nama_signup.clear()
            input_nama_signup.send_keys("Firman Pertama")
            
            input_email_signup = driver.find_element(By.CSS_SELECTOR, "input[data-qa='signup-email']")
            input_email_signup.clear()
            input_email_signup.send_keys(email_tetap) # Dikunci mati ke firman_test001@gmail.com
            
            print(f"[ROBOT] Mengisi form Signup dengan email: {email_tetap}")
            
            tombol_signup = driver.find_element(By.CSS_SELECTOR, "button[data-qa='signup-button']")
            hancurkan_sisa_iklan()
            driver.execute_script("arguments[0].click();", tombol_signup)
            
            time.sleep(2)
            hancurkan_sisa_iklan()

            # Mengisi detail profile baru (Halaman Enter Account Information)
            wait.until(EC.element_to_be_clickable((By.ID, "id_gender1"))).click()
            
            # Isi Password & Data Diri Pengguna
            driver.find_element(By.ID, "password").send_keys(password_tetap)
            driver.find_element(By.ID, "first_name").send_keys("Muhammad")
            driver.find_element(By.ID, "last_name").send_keys("Firmansyah")
            driver.find_element(By.ID, "address1").send_keys("Jl. Raya No. 20, Jakarta")
            driver.find_element(By.ID, "country").send_keys("Singapore")
            driver.find_element(By.ID, "state").send_keys("DKI Jakarta")
            driver.find_element(By.ID, "city").send_keys("Jakarta Selatan")
            driver.find_element(By.ID, "zipcode").send_keys("12345")
            driver.find_element(By.ID, "mobile_number").send_keys("081234567890")

            driver.execute_script("window.scrollBy(0, 400);")
            hancurkan_sisa_iklan()

            tombol_create_account = wait.until(EC.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Create Account')]")))
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", tombol_create_account)
            hancurkan_sisa_iklan()
            driver.execute_script("arguments[0].click();", tombol_create_account)
            
            # Verifikasi Sukses Registrasi
            papan_sukses = wait.until(EC.presence_of_element_located((By.XPATH, "//b[contains(text(), 'Account Created!')]")))
            assert papan_sukses.is_displayed()
            print(f"[VALIDASI] PASSED: Akun baru {email_tetap} berhasil didaftarkan!")

            tombol_continue = driver.find_element(By.CSS_SELECTOR, "a[data-qa='continue-button']")
            hancurkan_sisa_iklan()
            driver.execute_script("arguments[0].click();", tombol_continue)
            time.sleep(2)
            hancurkan_sisa_iklan()

        else:
            # JALUR LOGIN SUKSES DIRECT
            tombol_logout_check = wait.until(EC.presence_of_element_located((By.LINK_TEXT, "Logout")))
            assert tombol_logout_check.is_displayed()
            print(f"[VALIDASI] PASSED: Berhasil login langsung dengan akun tetap: {email_tetap}")

        # STEP LAST: LOGOUT KEMBALI AGAR BERSIH UNTUK FILE BERIKUTNYA
        print("[ROBOT] Melakukan proses Logout...")
        hancurkan_sisa_iklan()
        tombol_logout = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Logout")))
        driver.execute_script("arguments[0].click();", tombol_logout)
        
        tombol_login_awal = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "button[data-qa='login-button']")))
        assert tombol_login_awal.is_displayed()
        print(f"[VALIDASI] PASSED: Skenario 1 bersih. Akun {email_tetap} siap digunakan untuk test belanja!")

    except AssertionError as e:
        print("\n[GAGAL]: Validasi QA tidak terpenuhi.")
        raise e
    except Exception as e:
        print(f"\n[CRASH]: Kendala teknis terdeteksi: {e}")
        raise e
    finally:
        print("[ROBOT] Menutup browser...")
        driver.quit()