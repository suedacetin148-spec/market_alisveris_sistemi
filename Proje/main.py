"""programı başaltan ana dosya
Diğer iki dosyayı birbirine bağalar
"""

from market import Market
from menu import Menu

market = Market()

menu = Menu(market)

menu.main()
   