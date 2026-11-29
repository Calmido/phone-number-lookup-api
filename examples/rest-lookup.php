<?php
// Look up a phone number through Calmido's REST endpoint with your free key. PHP 8 with the curl extension, no dependencies.
// Usage: CALMIDO_API_KEY=cal_… php rest-lookup.php "+31 183 554 004" [nl|en|fr]

$number = $argv[1] ?? null;
$key = getenv('CALMIDO_API_KEY');
if (!$number || !$key) {
    fwrite(STDERR, "usage: CALMIDO_API_KEY=cal_… php rest-lookup.php NUMBER [nl|en|fr]\n");
    exit(1);
}

$ch = curl_init('https://api.calmido.com/developer/v1/lookup');
$retryAfter = null;
curl_setopt_array($ch, [
    CURLOPT_POST => true,
    CURLOPT_RETURNTRANSFER => true,
    CURLOPT_HTTPHEADER => ['content-type: application/json', "x-api-key: $key"],
    CURLOPT_POSTFIELDS => json_encode(['number' => $number, 'language' => $argv[2] ?? 'en']),
    CURLOPT_HEADERFUNCTION => function ($ch, $header) use (&$retryAfter) {
        if (stripos($header, 'retry-after:') === 0) {
            $retryAfter = trim(substr($header, 12));
        }
        return strlen($header);
    },
]);
$response = curl_exec($ch);
if ($response === false) {
    fwrite(STDERR, curl_error($ch) . "\n");
    exit(1);
}
$answer = json_decode($response, true, 512, JSON_THROW_ON_ERROR);

// 400 invalid_number, 401 missing_key or invalid_key, 429 rate_limited (see Retry-After).
$status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
if ($status !== 200) {
    fwrite(STDERR, "$status {$answer['error']}" . ($retryAfter ? ", retry in {$retryAfter}s" : '') . "\n");
    exit(1);
}
echo "{$answer['number']['international']}: {$answer['verdict']}, {$answer['report_count']} reports\n";
echo $answer['summary'], "\n";
