# Program importuje moduł converters i testuje funkcje przeliczające jednostki długości.
import converters

print('2m =', converters.m_to_cm(2), 'cm')
print('532cm =', converters.cm_to_m(532), 'm')
print('100cm =', round(converters.cm_to_inch(100), 2), 'inches')
print('5ft 10in =', converters.feet_inch_to_cm(5, 10), 'cm')
