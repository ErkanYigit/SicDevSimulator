from abc import ABC, abstractmethod
from typing import Dict, Any
from datetime import datetime

class GelistiriciBilesen(ABC):
    """
    Geliştirici bileşenlerinin temel sınıfı (Interface/Base Class)
    Tüm geliştirici türleri için ortak metodları tanımlar
    """
    def __init__(self, isim: str):
        self.isim = isim
        self._son_islem_zamani = None  # Protected değişken örneği
    
    @abstractmethod
    def kod_yaz(self, kod_parcasi: str) -> str:
        """Her geliştirici türü için özelleştirilmesi gereken metod"""
        pass
    
    def test_et(self, kod_parcasi: str) -> bool:
        """Yazılan kodun test edilmesi"""
        self._son_islem_zamani = datetime.now()
        print(f"🔍 {self.isim} tarafından test ediliyor: {kod_parcasi}")
        return True  # Basit simülasyon için her zaman başarılı

class FrontendGelistirici(GelistiriciBilesen):
    """Frontend geliştirici sınıfı"""
    def __init__(self, isim: str):
        super().__init__(isim)
        self.teknolojiler = ["HTML", "CSS", "JavaScript", "React"]
    
    def kod_yaz(self, kod_parcasi: str) -> str:
        """Frontend özelinde kod yazma işlemi"""
        print(f"💻 Frontend Geliştirici {self.isim} şu kodu yazıyor:")
        print(f"   {kod_parcasi}")
        return f"Frontend Kodu: {kod_parcasi}"
    
    def kullanici_arayuzu_olustur(self, sayfa_adi: str) -> str:
        """Frontend'e özel metod: Kullanıcı arayüzü oluşturma"""
        print(f"🎨 {self.isim} '{sayfa_adi}' için kullanıcı arayüzü oluşturuyor")
        return f"{sayfa_adi} arayüzü oluşturuldu"

class BackendGelistirici(GelistiriciBilesen):
    """Backend geliştirici sınıfı"""
    def __init__(self, isim: str):
        super().__init__(isim)
        self.teknolojiler = ["Python", "Django", "PostgreSQL", "REST API"]
    
    def kod_yaz(self, kod_parcasi: str) -> str:
        """Backend özelinde kod yazma işlemi"""
        print(f"⚙️ Backend Geliştirici {self.isim} şu kodu yazıyor:")
        print(f"   {kod_parcasi}")
        return f"Backend Kodu: {kod_parcasi}"
    
    def veri_tabani_baglantisi_kur(self, veritabani: 'Veritabani') -> bool:
        """Backend'e özel metod: Veritabanı bağlantısı kurma"""
        print(f"🔌 {self.isim} veritabanına bağlanıyor")
        return True

class Veritabani:
    """Veritabanı sınıfı - Kapsülleme örneği"""
    def __init__(self):
        self._veriler: Dict[int, Any] = {}  # Private veri deposu
        self.__son_id = 0  # Strictly private değişken
    
    def veri_ekle(self, kayit: Dict) -> int:
        """Veritabanına yeni kayıt ekleme"""
        self.__son_id += 1
        self._veriler[self.__son_id] = kayit
        print(f"📝 Veritabanına yeni kayıt eklendi (ID: {self.__son_id})")
        return self.__son_id
    
    def veri_oku(self, id: int) -> Dict:
        """Veritabanından kayıt okuma"""
        if id in self._veriler:
            print(f"📖 ID:{id} için veritabanından veri okunuyor")
            return self._veriler[id]
        return {}
    
    def durum_raporu(self) -> None:
        """Veritabanı durumunu yazdırma"""
        print("\n📊 Veritabanı Durum Raporu:")
        print(f"Toplam Kayıt Sayısı: {len(self._veriler)}")
        for id, veri in self._veriler.items():
            print(f"ID: {id} -> {veri}")

def is_akisi_simulasyonu():
    """Tam bir iş akışı simülasyonu"""
    print("\n🚀 Full Stack Geliştirici İş Akışı Simülasyonu Başlıyor...\n")
    
    # Nesneleri oluştur
    frontend_dev = FrontendGelistirici("Erkan")
    backend_dev = BackendGelistirici("Yigit")
    veritabani = Veritabani()
    
    # Backend geliştirici iş akışı
    print("\n📡 Backend Geliştirici İş Akışı:")
    backend_dev.veri_tabani_baglantisi_kur(veritabani)
    api_kodu = backend_dev.kod_yaz(
        "def kullanici_kaydet(data): return db.execute('INSERT INTO users...')"
    )
    backend_dev.test_et(api_kodu)
    
    # Veritabanı işlemleri
    yeni_kayit = {"isim": "Test Kullanıcı", "rol": "admin"}
    kayit_id = veritabani.veri_ekle(yeni_kayit)
    
    # Frontend geliştirici iş akışı
    print("\n🎯 Frontend Geliştirici İş Akışı:")
    frontend_dev.kullanici_arayuzu_olustur("Kullanıcı Paneli")
    ui_kodu = frontend_dev.kod_yaz(
        "const UserList = () => { fetch('/api/users').then(data => setUsers(data)) }"
    )
    frontend_dev.test_et(ui_kodu)
    
    # Veri okuma simülasyonu
    okunan_veri = veritabani.veri_oku(kayit_id)
    print(f"\n📱 Arayüzde Görüntülenen Veri: {okunan_veri}")
    
    # Final durum raporu
    veritabani.durum_raporu()

if __name__ == "__main__":
    is_akisi_simulasyonu()
