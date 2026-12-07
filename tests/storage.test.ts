import { tmpdir } from "node:os";
import { join } from "node:path";
import { describe, expect, it } from "vitest";
import { createLocalStorage } from "../packages/storage/src/index.js";

describe("local storage", () => {
  const storage = createLocalStorage(join(tmpdir(), "seyofi-storage-test"));

  it("refuses keys that escape the storage directory", async () => {
    await expect(storage.get("../outside")).rejects.toThrow("Invalid storage key");
    await expect(storage.put("a/../../outside", new Uint8Array())).rejects.toThrow(
      "Invalid storage key"
    );
  });

  it("returns null for a missing object", async () => {
    expect(await storage.get("ws/missing")).toBeNull();
  });
});
