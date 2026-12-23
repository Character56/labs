# Лабораторная работа №4. Проектирование классов

## Задание 1. Умный дом

```mermaid
classDiagram
    class SmartLight {
        +int brightness
        +str color
        -bool is_on
        +turn_on()
        +turn_off()
        +set_color(new_color)
    }
```

Состояние лампы скрыто и изменяется через публичные методы.

## Задание 2. Банковская карта

```mermaid
classDiagram
    class CreditCard {
        -str number
        -str cvc
        +str owner_name
        #float balance
        +pay(amount)
        -check_pin(pin) bool
    }
```

Номер карты, CVC и проверка PIN приватны. Баланс защищён.

## Задание 3. Иерархия RPG

```mermaid
classDiagram
    class Character {
        +str name
        +move()
    }
    class Archer {
        +shoot()
    }
    class Knight {
        +attack_sword()
    }
    Character <|-- Archer
    Character <|-- Knight
```

Лучник и рыцарь наследуют имя и движение от персонажа.

## Задание 4. Музыкальный плеер

```mermaid
classDiagram
    class Song {
        +str title
        +int duration
    }
    class Playlist {
        +str name
        +List~Song~ songs
    }
    Playlist "0..*" o-- "0..*" Song : содержит
```

Агрегация: песня может входить в несколько плейлистов и существовать отдельно.

## Задание 5. Служба доставки

```mermaid
classDiagram
    class Order {
        +str status
        +List~Product~ products
    }
    class Product {
        +str name
        +float price
    }
    class Deliverer {
        +float speed
    }
    class Courier {
        +call_client()
    }
    class Drone {
        +fly()
    }
    Deliverer <|-- Courier
    Deliverer <|-- Drone
    Order "1" *-- "1..*" Product : состоит из
    Order "0..*" o-- "1" Deliverer : назначен
```

Товары в контексте заказа принадлежат ему (композиция). Доставщик существует независимо (агрегация). Курьер и дрон наследуют скорость доставщика.

## Задание 6. Социальная сеть

```mermaid
classDiagram
    class User {
        +int user_id
        +str username
        +create_post(text)
    }
    class Post {
        +int post_id
        +str text
        +add_comment(text)
    }
    class Comment {
        +int comment_id
        +str text
    }
    User "1" *-- "0..*" Post : публикует
    Post "1" *-- "0..*" Comment : содержит
    User "1" -- "0..*" Comment : автор
```

В выбранной модели посты удаляются вместе с аккаунтом автора, поэтому связь пользователя и постов — композиция. Комментарии принадлежат посту и удаляются при его удалении. Связь между автором комментария и комментарием — обычная ассоциация.
