import asyncio

import aiohttp


async def main():

    client = aiohttp.ClientSession()

### Создание пользователя ###
    response = await client.post(
        "http://localhost:8080/users",
        json={
            "name": "Hugh Haffner",
            "password": "1234567",
            "email": "haf@ya.ru",
        }
    )
    print(response.status)
    print(await response.json())

### Изменение данных пользователя
    response = await client.patch(
        'http://localhost:8080/users/1',
        json={"name": "Genry Morgan"}
    )
    print(response.status)
    print(await response.json())

### Удаление пользователя
    response = await client.delete(
        'http://localhost:8080/users/2',
    )
    print(response.status)
    print(await response.json())

### Поиск пользователя по id
    response = await client.get(
        "http://localhost:8080/users/1",
    )
    print(response.status)
    print(await response.json())

### Создание объявления
    response = await client.post(
        "http://localhost:8080/adverts",
        json={
            "title": "Lada Niva",
            "description": "Black",
            "owner": 4,
        }
    )
    print(response.status)
    print(await response.json())

### Внесение изменений в объявление
    response = await client.patch(
        'http://localhost:8080/adverts/1',
        json={"title": "Lada 2107"}
    )
    print(response.status)
    print(await response.json())

### Удаление объявления
    response = await client.delete(
        'http://localhost:8080/adverts/2',
    )
    print(response.status)
    print(await response.json())

### Вывод информации об объявлении по id
    response = await client.get(
        "http://localhost:8080/adverts/3",
    )
    print(response.status)
    print(await response.json())


    await client.close()



asyncio.run(main())




