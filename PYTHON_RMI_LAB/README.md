# Python RMI Lab

A simple remote method invocation (RMI) example built with [Pyro5](https://pyro5.readthedocs.io/). The server exposes three `Product` objects through a Pyro5 name server, and the client calls their methods as if they were local objects.

## Project files

- `product.py` - Defines the abstract `Product` interface and the names used to register each product.
- `server.py` - Creates the product objects, starts a Pyro5 daemon, and registers the objects with the name server.
- `client.py` - Looks up the registered products and prints their names, descriptions, and prices.

## Requirements

- Python 3
- Pyro5

Install Pyro5 with the Python 3.13 launcher:

```powershell
py -3.13 -m pip install -r requirements.txt
```

If `py` is unavailable, use the full path to your Python executable instead:

```powershell
C:\Users\naldc\AppData\Local\Programs\Python\Python313\python.exe -m pip install -r requirements.txt
```

## Run the application

Open three PowerShell terminals in this project directory.

### 1. Start the Pyro5 name server

```powershell
py -3.13 -m Pyro5.nameserver
```

Keep this terminal running.

### 2. Start the product server

```powershell
py -3.13 -u server.py
```

The server registers the laptop, mobile, and tablet objects and waits for client requests.

### 3. Run the client

```powershell
py -3.13 client.py
```

The client retrieves each object by its Pyro5 name and prints its details.

## Registered products

| Product key | Pyro5 name |
| --- | --- |
| Laptop | `store.product.laptop` |
| Mobile | `store.product.mobile` |
| Tablet | `store.product.tablet` |

## How it works

1. The name server acts as a registry for remote objects.
2. `server.py` creates `ProductImpl` instances and registers them with the Pyro5 daemon.
3. Each object is assigned a stable name in the name server.
4. `client.py` creates proxies using `PYRONAME:` URIs.
5. Calls such as `product.get_name()` are sent to the server and executed remotely.

## Troubleshooting

- If the client reports that it cannot find the products, verify that the name server and `server.py` are both running.
- If the client cannot connect, verify that `server.py` is still running and that all processes are on the same network.
- Stop each running process with `Ctrl+C`.
