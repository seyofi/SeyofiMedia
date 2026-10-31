import { PrismaClient } from "@prisma/client";

const globalForPrisma = globalThis as unknown as { seyofiPrisma?: PrismaClient };

export const prisma = globalForPrisma.seyofiPrisma ?? new PrismaClient();

if (process.env.NODE_ENV !== "production") {
  globalForPrisma.seyofiPrisma = prisma;
}
