"""class kitab:
    ad = 'python'
    sehife = 300
    muellif = 'anonim'

k1 = kitab()
k2 = kitab()

print(k1.ad)
print(k2.sehife)

print(type(k1))
print(type(kitab))
print(isinstance(k1 , kitab))

print(k1 is k2)
print(id(k1) == id(k2))
print((id(k1))) 
print(id(k2))"""


"""class kitab:
    ad = 'python'
    sehife = 300
    muellif = 'anonim'

k1 = kitab()
k2 = kitab()

k1.sehife = 450

print('Addım 2:', k1.sehife, k2.sehife, kitab.sehife)

print(k1.__dict__.get('sehife'))

kitab.sehife = 500
print('Addım 4:', k1.sehife, k2.sehife, kitab.sehife)

del k1.sehife
print('del-dən sonra:', k1.sehife)
"""

"""class kitab:
    ad = 'python'
    sehife = 300
    muellif = 'anonim'

k1 = kitab()
k2 = k1
k3 = kitab()
k1.ad = 'Java'

print(k2.ad)
print(k3.ad)
print(k1 is k2)
print(k1 is k3)
print(id(k1) == id(k2))
print(id(k1) == id(k3))
print(id(k2) == id(k3))
print(k1)
print(k3)
print(k1 == k3)"""

"""class kitab:
    ad = 'python'
    sehife = 300
    muellif = 'anonim'

k1 = kitab()
k2 = kitab()
k1.reng = 'qirmizi'
print(k1.reng)
del k1.reng
print(k1.__dict__)
print(vars(k1))
print(dir(k1))"""

"""class Kitab:
    ad = 'Python'
    sehife = 300
    muellif = 'Anonim'

k1 = Kitab()
melumat = {'ad': 'Algoritmlər', 'sehife': 600, 'il': 2020}

for acar , deyer in melumat.items():
    setattr(k1 , acar , deyer)

print(k1.ad , k1.sehife , k1.il)
print(vars(k1))

print(hasattr(k1 , 'reng'))
setattr(k1 , 'reng' , 'mavi')
print(hasattr(k1 , 'reng'))
print(getattr(k1 , 'reng'))

delattr(k1 , 'ad')
print(k1.ad)
print(getattr(k1, 'qiymet', 0))"""


"""class say:
    n = 1

a = say()
b = say()
c = a

a.n = 2
say.n = 3
d = say()
c.n += 10
b.n += 100

print(a.n , b.n , c.n , d.n , say.n)"""

"""class Sebet:
    mehsullar = []         

s1 = Sebet()
s2 = Sebet()
s1.mehsullar.append('alma')

print(s2.mehsullar)
print(Sebet.mehsullar)
print(s1.mehsullar is s2.mehsullar)
print(s1.__dict__)
print(s2.__dict__)

s3 = Sebet()
s4 = Sebet()
s3.mehsullar = []
s4.mehsullar = []
s3.mehsullar.append('nar')
print(s3.mehsullar)
print(s4.mehsullar)
print(Sebet.mehsullar)

s5 = Sebet()
s5.mehsullar = ['heyva']           
print(Sebet.mehsullar)
print(s5.mehsullar)

s6 = Sebet()
s6.mehsullar.append('gilas')         
print(Sebet.mehsullar)
"""

"""class Kitab:
    sehife = 300

def qiymet_artir(Kitab):
        Kitab.sehife += 50

def yenile(kitab):
        kitab = Kitab()
        kitab.sehife = 1

k1 = Kitab()
k1.sehife = 100
qiymet_artir(k1)
yenile(k1)
print(k1.sehife)    """

"""import copy


class Hesab:
    pass


h1 = Hesab()
h1.ad = 'Ali'
h1.xerclər = [10, 20]

h2 = h1   # referans
h3 = copy.copy(h1)        # səthi kopya
h4 = copy.deepcopy(h1)    # dərin kopya


def goster(basliq):
    print(basliq)
    for ad, h in [('h1', h1), ('h2', h2), ('h3', h3), ('h4', h4)]:
        print(f'  {ad}: ad={h.ad}, xerclər={h.xerclər}')


goster('Başlanğıc:')

h1.ad = 'Veli'
goster('1) h1.ad = "Veli" sonra:')

h1.xerclər.append(30)
goster('2) h1.xerclər.append(30) sonra:')

print('h2 is h1:', h2 is h1)
print('h3 is h1:', h3 is h1)
print('h4 is h1:', h4 is h1)

print('h3.xerclər is h1.xerclər:', h3.xerclər is h1.xerclər)
print('h4.xerclər is h1.xerclər:', h4.xerclər is h1.xerclər)"""

"""class seyf:
    aciq = 'hami gore biler'
    _yarigizli = 'gormesen yaxsidir'
    __gizli = 'cox gizli'

s = seyf()

print(s.aciq)
print(s._yarigizli)
print(s._seyf__gizli)
print(dir(s))"""

"""class nokta:
    __slots__ = ('x' , 'y')

n = nokta()
n.x = 5 
n.y = 10

print(n.x , n.y)"""

"""n.__dict__   # AttributeError: 'Nokta' object has no attribute '__dict__'
vars(n)"""      # TypeError: vars() argument must have __dict__ attribute
# cagirmaq isdeyirikse slots olan yerde bu qaydada cagirmaliyiq :
"""print(getattr(n , 'x'))
print(nokta.__slots__)"""

"""class mehsul:
    _qiymet = 0
    _kod = 'X1'

    @property
    def qiymet(self):
        return self._qiymet

    @qiymet.setter
    def qiymet(self , yeni):
        if not isinstance(yeni , (int , float)):
            raise ValueError('qiymet eded olmalidir')
        if yeni < 0:
            raise ValueError("qiymet menfi olmamalidir")
        self._qiymet = yeni

    @property
    def kod(self):
        return self._kod

m = mehsul()
print(m.qiymet)
m.qiymet = 25
print(m.qiymet)
m.qiymet = -5 
m.qiymet = 'cox'
print(m.kod)
m.kod = 'y2'"""

