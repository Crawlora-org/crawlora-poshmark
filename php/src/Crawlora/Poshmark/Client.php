<?php

declare(strict_types=1);

namespace Crawlora\Poshmark;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'poshmark';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 8;
    public const OPERATION_IDS = ["poshmark-brand", "poshmark-brands", "poshmark-categories", "poshmark-category", "poshmark-closet", "poshmark-listing", "poshmark-search", "poshmark-trend"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"poshmark-brand": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-brand", "method": "GET", "params": [{"description": "Poshmark brand name, matching the path segment of a /brand/{name} URL", "in": "path", "name": "name", "required": true, "type": "string", "x-example": "Nike"}, {"description": "Opaque pagination cursor from a previous response's next_max_id. Omit for the first page", "in": "query", "name": "max_id", "type": "string"}], "path": "/poshmark/brand/{name}", "pathParams": ["name"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "poshmark-brands": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-brands", "method": "GET", "params": [], "path": "/poshmark/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "poshmark-categories": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-categories", "method": "GET", "params": [], "path": "/poshmark/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "poshmark-category": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-category", "method": "GET", "params": [{"description": "Poshmark category path segment, e.g. Women-Shoes, Men-Shirts", "in": "path", "name": "path", "required": true, "type": "string", "x-example": "Women-Shoes"}, {"description": "Opaque pagination cursor from a previous response's next_max_id. Omit for the first page", "in": "query", "name": "max_id", "type": "string"}], "path": "/poshmark/category/{path}", "pathParams": ["path"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "poshmark-closet": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-closet", "method": "GET", "params": [{"description": "Poshmark seller username, the path segment of a /closet/{username} URL", "in": "path", "name": "username", "required": true, "type": "string", "x-example": "maltimar"}, {"description": "Opaque pagination cursor from a previous response's next_max_id. Omit for the first page", "in": "query", "name": "max_id", "type": "string"}], "path": "/poshmark/closet/{username}", "pathParams": ["username"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "poshmark-listing": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-listing", "method": "GET", "params": [{"description": "Poshmark listing id, the trailing id segment of a /listing/{slug}-{id} URL", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "6a3fed1de9c77df92e2c0cc6"}], "path": "/poshmark/listing/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "poshmark-search": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-search", "method": "GET", "params": [{"description": "Free-text keyword search", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "nike jacket"}, {"description": "Department filter, e.g. Women, Men, Kids", "in": "query", "name": "department", "type": "string", "x-example": "Men"}, {"description": "Opaque pagination cursor from a previous response's next_max_id. Omit for the first page", "in": "query", "name": "max_id", "type": "string"}, {"collectionFormat": "multi", "description": "Size filter, repeatable (size=M&size=L matches either), using the size labels listings carry (XS, S, M, L, XL, OS, 6, 10). An unknown label matches nothing. Applies to the first page and to max_id pages", "in": "query", "items": {"type": "string"}, "name": "size", "type": "array"}, {"collectionFormat": "multi", "description": "Price range in whole dollars as min-max, repeatable (price=0-25&price=25-50). First page only: with max_id it returns 400 because the pagination API ignores price", "in": "query", "items": {"type": "string"}, "name": "price", "type": "array"}], "path": "/poshmark/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "department", "type": "string"}, {"in": "query", "name": "max_id", "type": "string"}, {"collectionFormat": "multi", "in": "query", "name": "size", "type": "array"}, {"collectionFormat": "multi", "in": "query", "name": "price", "type": "array"}], "security": ["ApiKeyAuth"]}, "poshmark-trend": {"bodyParam": null, "bodyRequired": false, "id": "poshmark-trend", "method": "GET", "params": [{"description": "Poshmark trend/showroom id, the trailing id segment of a /trend/{slug}-{id} URL", "in": "path", "name": "id", "required": true, "type": "string", "x-example": "964e80193927e69b518f631b"}, {"description": "Opaque pagination cursor from a previous response's next_max_id. Omit for the first page", "in": "query", "name": "max_id", "type": "string"}], "path": "/poshmark/trend/{id}", "pathParams": ["id"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "max_id", "type": "string"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-poshmark-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brand(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-brand", $params, $responseType);
    }
    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-brands", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-categories", $params, $responseType);
    }
    public function category(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-category", $params, $responseType);
    }
    public function closet(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-closet", $params, $responseType);
    }
    public function listing(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-listing", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-search", $params, $responseType);
    }
    public function trend(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("poshmark-trend", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
