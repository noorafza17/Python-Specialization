#polymorphysim: same name of functions are used in different classses which are not related to each other. 
class India:
    def capital(self):
        print("New Delhi is the capital of India")
    def language(self):
        print("India's national language is Hindi")
class USA:
    def capital(self):
        print("America is the capital of USA")
    def language(self):
        print("USA's national language is American English")
class UAE:
    def capital(self):
        print("Abu Dhabi is the capital of UAE")
    def language(self):
        print("UAE's national language is Arabic")


india=India()
india.capital()
india.language()
usa=USA()
usa.capital()
usa.language()
uae=UAE()
uae.capital()
uae.language()


for i in (india,usa,uae):
    i.capital()
    i.language()