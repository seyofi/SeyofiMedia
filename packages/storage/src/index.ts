import { mkdir, readFile, rm, writeFile } from "node:fs/promises";
import { dirname, resolve, sep } from "node:path";

/** Binary object storage. An S3-compatible adapter (MinIO, R2) comes with deployment. */
export interface ObjectStorage {
  put(key: string, data: Uint8Array): Promise<void>;
  get(key: string): Promise<Uint8Array<ArrayBuffer> | null>;
  delete(key: string): Promise<void>;
}

export function createLocalStorage(rootDirectory: string): ObjectStorage {
  const root = resolve(rootDirectory);

  const pathFor = (key: string) => {
    const path = resolve(root, key);
    if (!path.startsWith(root + sep)) {
      throw new Error(`Invalid storage key: ${key}`);
    }
    return path;
  };

  return {
    async put(key, data) {
      const path = pathFor(key);
      await mkdir(dirname(path), { recursive: true });
      await writeFile(path, data, { flag: "wx" });
    },
    async get(key) {
      try {
        return new Uint8Array(await readFile(pathFor(key)));
      } catch (error) {
        if ((error as NodeJS.ErrnoException).code === "ENOENT") return null;
        throw error;
      }
    },
    async delete(key) {
      await rm(pathFor(key), { force: true });
    }
  };
}
