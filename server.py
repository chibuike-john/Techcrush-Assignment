import csv
import datetime
from http.server import SimpleHTTPRequestHandler, HTTPServer
import os
import urllib.parse

CSV_FILE = "submissions.csv"


class TechcrushHandler(SimpleHTTPRequestHandler):

    def do_POST(self):
        if self.path == "/submit":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length).decode("utf-8")
            fields = urllib.parse.parse_qs(post_data)

            name = fields.get("name", ["N/A"])[0]
            course = fields.get("course", ["N/A"])[0]
            repo = fields.get("repo", ["N/A"])[0]
            sub_date = fields.get("date", ["N/A"])[0]
            notes = fields.get("notes", ["None"])[0].replace("\n", " ")
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            file_exists = os.path.isfile(CSV_FILE)
            with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                if not file_exists:
                    writer.writerow([
                        "Timestamp",
                        "Candidate Name",
                        "Course",
                        "Repo URL",
                        "Submission Date",
                        "Notes",
                    ])
                writer.writerow([timestamp, name, course, repo, sub_date, notes])

            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            receipt_html = f"""
            <!DOCTYPE html>
            <html>
            <head><title>Submission Received</title><link rel="stylesheet" href="style.css"></head>
            <body>
                <div class="container">
                    <header><span class="badge">Confirmed</span><h1>Assignment Logged!</h1></header>
                    <div class="guidelines">
                        <p><strong>Candidate:</strong> {name}</p>
                        <p><strong>Course:</strong> {course}</p>
                        <p><strong>Repository:</strong> {repo}</p>
                        <p><strong>Date:</strong> {sub_date}</p>
                        <p><strong>Server Timestamp:</strong> {timestamp}</p>
                    </div>
                    <a href="/"><button type="button">Submit Another Response</button></a>
                </div>
            </body>
            </html>
            """
            self.wfile.write(receipt_html.encode("utf-8"))


if __name__ == "__main__":
    PORT = 8000
    server = HTTPServer(("0.0.0.0", PORT), TechcrushHandler)
    print(f"Techcrush Portal running on http://0.0.0:{PORT}")
    server.serve_forever()
