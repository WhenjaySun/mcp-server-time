from server import app

print("Routes:")
print("App attributes:", dir(app))
try:
    print("Routes via router:", app.router.routes)
except Exception as e:
    print("Error accessing router.routes:", e)

