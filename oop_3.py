"""class Telebe:
    def __init__(self, ad, yas, bal):
        self.ad = ad
        self.yas = yas
        self.bal = bal

    def __eq__(self, other):
        return self.ad == other.ad and self.bal == other.bal

    def __lt__(self, other):
        return self.bal < other.bal

    def __repr__(self):
        return f'Telebe({self.ad!r}, {self.yas}, {self.bal})'

t1 = Telebe('Aysel', 19, 85)
t2 = Telebe('Orxan', 20, 72)
t3 = Telebe('Aysel' , 19 , 85)
print(t1 == Telebe('Aysel', 19, 85)) 
print(t1 == t2)
print(t1 == t3)
print(t2 < t1)     
print(sorted([t1, t2]))            
print(max([t1, t2]).ad) """


"""class SoftwareDeveloper:
    knowledge_languages = []

    def __init__(self, first_name: str, last_name: str):
        self.first_name = first_name
        self.last_name = last_name

    def add_new_language(self, input_language: str) -> str:
        lst_language = input_language.split(',')

        for item in lst_language:
            if item not in self.knowledge_languages:
                self.knowledge_languages.append(item)

        return 'Language has been added.'

    def show_info(self):
        return (
            f'First Name: {self.first_name}\n'
            f'Last Name: {self.last_name}\n'
            f'Languages: {self.knowledge_languages}'
        )


s1 = SoftwareDeveloper(first_name='Valiyev', last_name='Elton')
print(
    s1.add_new_language(input_language='python, c#, vb.net')
)
print(
    s1.show_info()
)"""


"""class Heyvan:

    def __init__(self , ad):
        self.ad = ad

    def ses(self):
        return '...'

    def tanit(self):
        return f'{self.ad}: {self.ses()}'

class it(Heyvan):
    def ses(self):
        return 'hav'

class pisik(Heyvan):
    def ses(self):
        return 'miyau'

for h in [Heyvan('Namelum'), it('Rex'), pisik('Tom')]:
    print(h.tan_it())"""

"""class neqliyyat:
    def __init__(self , marka : str , suret : int):
        self.marka = marka 
        self.suret = suret

    def __str__(self):
        return f'{self.marka} ({self.suret} km/s)'

class avtomobil(neqliyyat):
    def __init__(self, marka, suret , qapi):
        super().__init__(marka, suret)
        self.qapi = qapi

    def __str__(self):
        return super().__str__() + f', {self.qapi} qapi'

a = avtomobil('bmw' , 240 , 4)
print(a)
print(a.qapi)
print(vars(a))"""

"""class Isci():
    def __init__(self , ad , maas):
        self.ad = ad
        self.maas = maas

    def maas_hesabla(self):
        return self.maas

class Menecer(Isci):
    def __init__(self , ad , maas , bonus):
        super().__init__(ad  , maas)
        self.bonus = bonus

    def maas_hesabla(self):
        return super().maas_hesabla() + self.bonus

class Satici(Isci):
    def __init__(self, ad, maas , satis , faiz = 0.1):
        super().__init__(ad , maas)
        self.satis = satis
        self.faiz = faiz

    def maas_hesabla(self):
        return super().maas_hesabla() + (self.satis*self.faiz)

isciler = [Isci('Ali', 1000), Menecer('Veli', 2000, 500), Satici('Aysel', 800, 5000)]
for i in isciler:
    print(i.ad, i.maas_hesabla())
print(sum(i.maas_hesabla() for i in isciler))"""

"""class Insan:
    def __init__(self, ad):
        self.ad = ad


class Telebe(Insan):
    pass


class Muellim(Insan):
    pass


s = [Insan('A'), Telebe('B'), Telebe('C'), Muellim('D')]

print(sum(isinstance(x, Insan) for x in s),
    sum(isinstance(x, Telebe) for x in s),
    sum(type(x) is Insan for x in s))"""

"""class Hesab:
    def __init__(self, ad, balans=0):
        self.ad = ad
        self.balans = balans

    def _yoxla(self, mebleg):
        if not isinstance(mebleg, (int, float)) or mebleg <= 0:
            raise ValueError('mebleg eded olmali ve 0 dan boyuk olmalidir')

    def artir(self, mebleg):
        self._yoxla(mebleg)
        self.balans += mebleg

    def azalt(self, mebleg):
        self._yoxla(mebleg)
        if self.balans >= mebleg:
            self.balans -= mebleg
            return True
        return False


class KreditHesab(Hesab):
    def __init__(self, ad, balans=0, limit=0):
        super().__init__(ad, balans)
        self.limit = limit

    def azalt(self, mebleg):
        self._yoxla(mebleg)
        if self.balans + self.limit >= mebleg:
            self.balans -= mebleg
            return True
        return False

class EmanetHesab(Hesab):
    def faiz_elave(self, faiz):
        self.balans += self.balans * faiz / 100

h = Hesab('Ali', 100)
print(h.azalt(150), h.balans)

k = KreditHesab('Veli', 100, 200)
print(k.azalt(250), k.balans)
print(k.azalt(100), k.balans)

e = EmanetHesab('Aysel', 1000)
e.faiz_elave(5)
print(e.balans)"""

"""
import math
class Shekil:
    def __init__(self, ad):
        self.ad = ad

    def sahe(self):
        raise NotImplementedError('sahe() yazilmalidir')

    def __str__(self):
        return f'{self.ad}: {self.sahe():.2f}'

class Duzbucaqli(Shekil):
    def __init__(self, en, uz):
        super().__init__('Duzbucaqli')
        self.en = en
        self.uz = uz

    def sahe(self):
        return self.en * self.uz

class Daire(Shekil):
    def __init__(self, r):
        super().__init__('Daire')
        self.r = r

    def sahe(self):
        return math.pi * self.r ** 2

sh = [Duzbucaqli(3, 4), Daire(2), Duzbucaqli(5, 5)]
for x in sh:
    print(x)
print('En boyuk:', max(sh, key=lambda x: x.sahe()))
print([x.ad for x in sorted(sh, key=lambda x: x.sahe())])
Shekil('x').sahe()"""


