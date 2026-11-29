// Look up a phone number through Calmido's MCP endpoint. Go standard library only.
// Usage: go run lookup.go "+31 183 554 004" [nl|en|fr]
package main

import (
	"bufio"
	"bytes"
	"encoding/json"
	"fmt"
	"net/http"
	"os"
	"strings"
)

const endpoint = "https://www.calmido.com/api/mcp"

func main() {
	if len(os.Args) < 2 {
		fmt.Fprintln(os.Stderr, "usage: go run lookup.go NUMBER [nl|en|fr]")
		os.Exit(1)
	}
	language := "en"
	if len(os.Args) > 2 {
		language = os.Args[2]
	}
	body, _ := json.Marshal(map[string]any{
		"jsonrpc": "2.0", "id": 1, "method": "tools/call",
		"params": map[string]any{
			"name":      "lookup_phone_number",
			"arguments": map[string]string{"number": os.Args[1], "language": language},
		},
	})
	req, _ := http.NewRequest("POST", endpoint, bytes.NewReader(body))
	req.Header.Set("content-type", "application/json")
	req.Header.Set("accept", "application/json, text/event-stream")
	resp, err := http.DefaultClient.Do(req)
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	defer resp.Body.Close()

	// The answer comes as one server-sent event: a line starting with "data: ".
	var message struct {
		Error  *struct{ Message string } `json:"error"`
		Result struct {
			IsError           bool `json:"isError"`
			Content           []struct{ Text string }
			StructuredContent struct {
				Number struct {
					International string `json:"international"`
				} `json:"number"`
				Verdict     string `json:"verdict"`
				ReportCount int    `json:"report_count"`
				Summary     string `json:"summary"`
			} `json:"structuredContent"`
		} `json:"result"`
	}
	scanner := bufio.NewScanner(resp.Body)
	scanner.Buffer(nil, 1<<20)
	for scanner.Scan() {
		if line, ok := strings.CutPrefix(scanner.Text(), "data: "); ok {
			if err := json.Unmarshal([]byte(line), &message); err != nil {
				fmt.Fprintln(os.Stderr, err)
				os.Exit(1)
			}
			break
		}
	}
	if message.Error != nil {
		fmt.Fprintln(os.Stderr, message.Error.Message)
		os.Exit(1)
	}
	if message.Result.IsError {
		fmt.Fprintln(os.Stderr, message.Result.Content[0].Text)
		os.Exit(1)
	}
	a := message.Result.StructuredContent
	fmt.Printf("%s: %s, %d reports\n%s\n", a.Number.International, a.Verdict, a.ReportCount, a.Summary)
}
