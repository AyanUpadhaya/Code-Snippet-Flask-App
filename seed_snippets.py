# seed.py
import os
from dotenv import load_dotenv
from models import db, Snippet
from app import app

load_dotenv()

# Sample snippets
SEED_SNIPPETS = [
    {
        "title": "Hello World in Python",
        "language": "python",
        "code": '''print("Hello, World!")'''
    },
    {
        "title": "JavaScript Fetch Example",
        "language": "javascript",
        "code": '''fetch("https://api.example.com")
  .then(res => res.json())
  .then(data => console.log(data))
  .catch(err => console.error(err));'''
    },
    {
        "title": "Simple Express Server",
        "language": "javascript",
        "code": '''const express = require("express");
const app = express();
app.get("/", (req, res) => res.send("Hello Express"));
app.listen(3000);'''
    },
    {
        "title": "Basic HTML Page",
        "language": "html",
        "code": '''<!DOCTYPE html>
<html>
  <head><title>Sample</title></head>
  <body><h1>Hello World</h1></body>
</html>'''
    },
    {
        "title": "Simple SQL Query",
        "language": "sql",
        "code": '''SELECT id, title, created_at FROM snippet ORDER BY created_at DESC;'''
    },
    {
        "title": "Go HTTP Server",
        "language": "go",
        "code": '''package main
import (
	"fmt"
	"net/http"
)
func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		fmt.Fprintln(w, "Hello from Go")
	})
	http.ListenAndServe(":8080", nil)
}'''
    },
    {
        "title": "Rust Ownership Example",
        "language": "rust",
        "code": '''fn main() {
    let s = String::from("hello");
    takes_ownership(s);
    // s no longer valid here
}
fn takes_ownership(some_string: String) {
    println!("{}", some_string);
}'''
    },
    {
        "title": "PHP Hello World",
        "language": "php",
        "code": '''<?php
echo "Hello, World!";
?>'''
    },
    {
        "title": "C Program Example",
        "language": "c",
        "code": '''#include <stdio.h>

int main() {
    printf("Hello from C!");
    return 0;
}'''
    },
    {
        "title": "Markdown Example",
        "language": "markdown",
        "code": '''# Markdown Title

Some **bold text**, some *italic text*.

- Item 1
- Item 2
'''
    }
]

with app.app_context():
    print("Clearing existing snippets...")
    Snippet.query.delete()
    db.session.commit()

    print("Seeding snippets...")
    for snip in SEED_SNIPPETS:
        db.session.add(Snippet(**snip))

    db.session.commit()
    print("Seeding complete!")
