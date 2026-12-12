"""class telebe:
    def __init__(self , ad , yas , bal):
        self.name = ad 
        self.yasi = yas
        self.result = bal

t1 = telebe('Aysel' , 19 , 85)
t2 = telebe('orxan' , 20 , 72)

print(t1.name, t1.yasi, t1.result)    
print(t2.name, t2.yasi, t2.result)
print(vars(t1))
print(t2.__dict__)"""

"""class Hesab:
    def __init__(self , ad , pul = 0):
        self.name = ad 
        self.money = pul

    def artir(self , mebleg):
        self.money += mebleg

    def goster(self):
        print(f'{self.name}: {self.money} AZN')

h = Hesab('Ali', 500)
h.artir(200)
h.goster()                  
Hesab('Veli').goster()"""

"""class Hesab:

    def __init__(self , name , money = 0):
        self.ad = name
        self.pul = money

    def artir(self , mebleg):
        self.pul += mebleg

    def azalt(self , mebleg):
        if self.pul >= mebleg:
            self.pul -= mebleg
            return True
        else:
            return False

    def gosder(self):
        print(f'{self.ad}: {self.pul} AZN')

h = Hesab('ali' , 100)
print(h.azalt(30))
print(h.pul)
print(h.azalt(500))
print(h.pul)"""

"""class Telebe:
    def __init__(self , ad , yas , bal):
        self.ad = ad
        self.yas = yas
        self.bal = bal

    def __str__(self):
        return f'{self.ad} ({self.yas} yas , bal: {self.bal})'
    
t1 = Telebe('aysel' , 19 , 85)
print(t1)
print(str(t1))
print(f'Telebe : {t1}')
"""

"""class Mehsul:
    say = 0
    valyuta = 'azn'

    def __init__(self , ad , qiymet):
        self.name = ad
        self.price = qiymet

        Mehsul.say += 1

    def __str__(self):
        return f'{self.name}: {self.price} {self.valyuta}'
    
m1 = Mehsul('Alma', 2)
m2 = Mehsul('Armud', 3)
print(Mehsul.say)        
print(m1)              
Mehsul.valyuta = 'USD'
print(m2)"""

"""class Nokta:
    def __init__(self , x , y):
        self.x = x
        self.y = y

    def __str__(self):
        return f'({self.x} , {self.y})'

    def __repr__(self):
        return f'{type(self).__name__} ({self.x} , {self.y})'

n1 = Nokta(1 , 2)
n2 = Nokta(3 , 4)

print(n1)
print([n1 , n2])
print(repr(n1))
"""
"""class Hesab:
    def __init__(self , ad , balans = 0):
        self.ad = ad
        self.balans = balans

    def artir(self , mebleg):
        if not isinstance(mebleg, (int, float)) or mebleg <= 0:
            raise ValueError('girdiyiniz reqem olmali ve 0 dan boyuk olmalidir')
        else :
            self.balans += mebleg

    def azalt(self , mebleg):
        if not isinstance(mebleg, (int, float)) or mebleg <= 0:
            raise ValueError('girdiyiniz reqem olmali ve 0 dan boyuk olmalidir')
        else:
            if self.balans >= mebleg:
                self.balans -= mebleg
                return True
            else:
                return False
                
    def kocur(self , basga_hesab , mebleg):
        if self.azalt(mebleg=mebleg) == True:
            basga_hesab.artir(mebleg)
            return True 
        return False

h1 = Hesab('Ali' , 500)
h2 = Hesab('Veli' , 100)

print(h1.kocur(h2 , 200))
print(h1.balans, h2.balans)
print(h1.kocur(h2, 1000))
print(h1.balans, h2.balans)"""

"""class Kitab():
    def __init__(self , ad , muellif , sehife):
        self.ad = ad 
        self.muellif = muellif
        self.sehife = sehife

    def __str__(self):
        return f'{self.ad} ({self.muellif} , {self.sehife} seh.)'

kitablar = [
    Kitab('1984', 'Orwell', 328),
    Kitab('Dune', 'Herbert', 612),
    Kitab('Animal Farm', 'Orwell', 112),
    Kitab('Python', 'Anonim', 300),
    Kitab('Hobbit', 'Tolkien', 310),
]

cem = sum(k.sehife for k in kitablar)
print('cem: ' , cem)

en_qalin = max(kitablar , key=lambda k : k.sehife)
print('Ən qalın:', en_qalin) 

orwell = [k for k in kitablar if k.muellif.lower() == 'orwell']
print('Orwell kitabları:')
for k in orwell:
    print('  ', k) 

sirali = sorted(kitablar , key=lambda k : k.sehife)
print('Sıralanmış:')
for k in sirali:
    print('  ', k)"""

"""class Kitab:

    def __init__(self , ad , muellif , sehife):
        self.ad = ad
        self.muellif = muellif
        self.sehife = sehife

    def __str__(self):
        return f'{self.ad} ({self.muellif} , {self.sehife} seh.)'

class Kitabxana :
    def __init__(self):
        self.kitablar = []

    def elave_et(self , kitab):
        self.kitablar.append(kitab)

    def axtar(self , ad):
        for k in self.kitablar:
            if k.ad == ad:
                return k
        return None

    def sil(self , ad):
        k = self.axtar(ad)          
        if k is not None:
            self.kitablar.remove(k)
            return True
        return False

    def gosder(self):
        for k in self.kitablar:
            print(k)

lib = Kitabxana()
lib.elave_et(Kitab('1984', 'Orwell', 328))
lib.elave_et(Kitab('Dune', 'Herbert', 612))
print(lib.axtar('Dune'))        
print(lib.axtar('Yoxdur'))      
print(lib.sil('1984')) """


