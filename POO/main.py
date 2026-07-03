class Lenguaje:
    def __init__(self, nombre, año):
        self.nombre = nombre
        self.año = año
    def descripción(self):
        print('%s fue creado en %s' % (self.nombre, self.año))

javascript = Lenguaje('JavaScript', 1955)
javascript.descripción()
html = Lenguaje('HTML', 1993)
html.descripción()
css= Lenguaje('CSS',1996)
css.descripción()