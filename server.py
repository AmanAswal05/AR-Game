import http.server
import os

def main():
    server_address = ('localhost', 8000)
    httpd = http.server.HTTPServer(server_address, http.server.SimpleHTTPRequestHandler)

    print("==================================================================")
    print("  LOCAL SERVER RUNNING AT: http://localhost:8000")
    print("==================================================================")
    print("\nInstructions:")
    print("1. Open http://localhost:8000 in your browser.")
    print("2. Grant camera permissions when prompted.")
    print("3. Enjoy the AR Face HUD and NEON DODGE game!\n")
    print("Press Ctrl+C to stop the server.")

    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    main()
