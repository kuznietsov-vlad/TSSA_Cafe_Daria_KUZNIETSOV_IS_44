# Café Daria, лабораторні з ТССА

Кузнєцов Владислав, ІС-44. Теорія систем та системний аналіз, роботи №1–8.

Система: сайт кав'ярні з меню і бронюванням столиків.

Сторінка з діаграмами і запуском коду: https://kuznietsov-vlad.github.io/TSSA_Cafe_Daria_KUZNIETSOV_IS_44/

## Що де лежить

| Папка | Що там |
|---|---|
| [1_zahotovky_umbrello](1_zahotovky_umbrello) | **заготовки**: код, який створив майстер Umbrello, методи порожні |
| [2_robochyi_kod](2_robochyi_kod) | **робочий код**: ті самі класи, але дописані, з базою і тестами |
| [diagramy](diagramy) | файли Umbrello і картинки діаграм |

## Який файл до якої роботи

| Робота | Діаграма | Заготовка | Робочий код |
|---|---|---|---|
| 1. Випадки використання | [LR1](diagramy/LR1.png) | [Guest.py](1_zahotovky_umbrello/Guest.py) | [Guest.py](2_robochyi_kod/Guest.py) |
| 2. Класи | [LR2](diagramy/LR2.png) | [Admin.py](1_zahotovky_umbrello/Admin.py) | [Admin.py](2_robochyi_kod/Admin.py) |
| 3. Послідовність | [LR3](diagramy/LR3.png) | [Table.py](1_zahotovky_umbrello/Table.py) | [Table.py](2_robochyi_kod/Table.py) |
| 4. Співпраця | [LR4](diagramy/LR4.png) | [MailService.py](1_zahotovky_umbrello/MailService.py) | [MailService.py](2_robochyi_kod/MailService.py) |
| 5. Стани | [LR5](diagramy/LR5.png) | [Booking.py](1_zahotovky_umbrello/Booking.py) | [Booking.py](2_robochyi_kod/Booking.py) |
| 6. Діяльність | [LR6](diagramy/LR6.png) | [Booking.py](1_zahotovky_umbrello/Booking.py) | [main.py](2_robochyi_kod/main.py) |
| 7. Компоненти | [LR7](diagramy/LR7.png) | [MenuItem.py](1_zahotovky_umbrello/MenuItem.py) | [MenuItem.py](2_robochyi_kod/MenuItem.py) |
| 8. Сутності | [LR8](diagramy/LR8.png) | немає | [cafe_daria.sql](2_robochyi_kod/cafe_daria.sql), [database.py](2_robochyi_kod/database.py) |

## Запуск

```
cd 2_robochyi_kod
python main.py
```

Без встановлення: вкладка **Actions**, останній запуск, крок «Показати бронювання (main.py)».
