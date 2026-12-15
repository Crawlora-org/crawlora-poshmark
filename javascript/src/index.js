import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class PoshmarkClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-poshmark-js/0.1.0" });
    this["brand"] = (...args) => this.request("poshmark-brand", ...args);
    this["brands"] = (...args) => this.request("poshmark-brands", ...args);
    this["categories"] = (...args) => this.request("poshmark-categories", ...args);
    this["category"] = (...args) => this.request("poshmark-category", ...args);
    this["closet"] = (...args) => this.request("poshmark-closet", ...args);
    this["listing"] = (...args) => this.request("poshmark-listing", ...args);
    this["search"] = (...args) => this.request("poshmark-search", ...args);
    this["trend"] = (...args) => this.request("poshmark-trend", ...args);
  }
}

export { PoshmarkClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default PoshmarkClient;
