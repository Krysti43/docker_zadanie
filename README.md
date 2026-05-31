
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
## azure
ssh -i /home/krystian/Pobrane/docker_key.pem azureuser@20.215.33.70
