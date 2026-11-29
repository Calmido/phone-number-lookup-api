<?php
// Look up a phone number through Calmido's MCP endpoint. PHP 8 with the curl extension, no dependencies.
// Usage: php lookup.php "+31 183 554 004" [nl|en|fr]

$number = $argv[1] ?? null;
if (!$number) {
    fwrite(STDERR, "usage: php lookup.php NUMBER [nl|en|fr]\n");
    exit(1);
}

$ch = curl_init('https://www.calmido.com/api/mcp');
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => ['content-type: application/json', 'accept: application/json, text/event-stream'],
    CURLOPT_POSTFIELDS => json_encode([
        'jsonrpc' => '2.0',
        'id' => 1,
        'method' => 'tools/call',
        'params' => [
            'name' => 'lookup_phone_number',
            'arguments' => ['number' => $number, 'language' => $argv[2] ?? 'en'],
        ],
    ]),
]);
$response = curl_exec($ch);
if ($response === false) {
    fwrite(STDERR, curl_error($ch) . "\n");
    exit(1);
}

// The answer comes as one server-sent event: a line starting with "data: ".
foreach (explode("\n", $response) as $line) {
    if (str_starts_with($line, 'data: ')) {
        $message = json_decode(substr($line, 6), true, 512, JSON_THROW_ON_ERROR);
        break;
    }
}
if (isset($message['error'])) {
    fwrite(STDERR, $message['error']['message'] . "\n");
    exit(1);
}
if ($message['result']['isError'] ?? false) {
    fwrite(STDERR, $message['result']['content'][0]['text'] . "\n");
    exit(1);
}
$answer = $message['result']['structuredContent'];
echo "{$answer['number']['international']}: {$answer['verdict']}, {$answer['report_count']} reports\n";
echo $answer['summary'], "\n";
