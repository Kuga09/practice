from Decagon import Decagon

def main():
    side = float(input('Введите длину стороны правильного десятиугольника: '))
    decagon = Decagon(side)
    
    decagon.inscribed_circle()
    print()
    decagon.circumscribed_circle()
    print()
    decagon.decagon_info()
    decagon.draw()

if __name__ == '__main__':
    main()