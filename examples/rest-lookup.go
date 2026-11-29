// Look up a phone number through Calmido's REST endpoint with your free key. Go standard library only.
// Usage: CALMIDO_API_KEY=cal_… go run rest-lookup.go "+31 183 554 004" [nl|en|fr]
package main

import (
	"bytes"
	"encoding/json"
	"fmt"
	"net/http"
	"os"
)

const endpoint = "https://api.calmido.com/developer/v1/lookup"

func main() {
	key := os.Getenv("CALMIDO_API_KEY")
	if len(os.Args) < 2 || key == "" {
		fmt.Fprintln(os.Stderr, "usage: CALMIDO_API_KEY=cal_… go run rest-lookup.go NUMBER [nl|en|fr]")
		os.Exit(1)
	}
	language := "en"
	if len(os.Args) > 2 {
		language = os.Args[2]
	}
	body, _ := json.Marshal(map[string]string{"number": os.Args[1], "language": language})
	req, _ := http.NewRequest("POST", endpoint, bytes.NewReader(body))
	req.Header.Set("content-type", "application/json")
	req.Header.Set("x-api-key", key)
	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	var answer struct {
		Error  string `json:"error"`
		Number struct {
			International string `json:"international"`
		} `json:"number"`
		Verdict     string `json:"verdict"`
		ReportCount int    `json:"report_count"`
		Summary     string `json:"summary"`
	}
	if err := json.NewDecoder(resp.Body).Decode(&answer); err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	// 400 invalid_number, 401 missing_key or invalid_key, 429 rate_limited (see Retry-After).
	if resp.StatusCode != http.StatusOK {
		fmt.Fprintf(os.Stderr, "%d %s", resp.StatusCode, answer.Error)
		if retry := resp.Header.Get("Retry-After"); retry != "" {
			fmt.Fprintf(os.Stderr, ", retry in %ss", retry)
		}
		fmt.Fprintln(os.Stderr)
		os.Exit(1)
	}
	fmt.Printf("%s: %s, %d reports\n%s\n", answer.Number.International, answer.Verdict, answer.ReportCount, answer.Summary)
}
