package main

import (
	"fmt"
	"log"
	"net/http"
)
func hello(w http.ResponseWriter, r *http.Request) {
	fmt.Fprintln(w, "Hello from Docker")
}
func main() {
	http.HandleFunc("/",hello)
	log.Println("Server started on :8081")
	log.Fatal(http.ListenAndServe(":8081", nil))
}
