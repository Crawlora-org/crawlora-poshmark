import { PoshmarkClient } from "../src/index.js";

const client = new PoshmarkClient({ apiKey: "test-key" });
void client.brand({"name": "sample"});
void client.request("poshmark-brand", {"name": "sample"});
const streamResponse: Promise<Response> = client.request("poshmark-brand", {"name": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("poshmark-brand", {"name": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.brand({"name": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("poshmark-brand", {"name": "sample", "max_id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("poshmark-brand", {"name": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("poshmark-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.brand();
