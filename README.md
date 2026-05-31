
## Uruchomienie


```bash
docker compose up --build
```

## Adres:


http://localhost:5000

## Hasło
haslo123
## Sprawdzenie danych w bazie

## Wejście do kontenera MySQL:

```bash
docker exec -it mysql_kontener mysql -u root -p 
```


## Zatrzymanie

```bash
docker compose down
```

## Usunięcie danych:

```bash
docker compose down -v
```
