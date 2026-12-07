export { prisma } from "./client.js";
export { createAdvertisingProposal } from "./vertical-slice-repository.js";
export type {
  AdvertisingProposal,
  AdvertisingProposalInput,
  VerticalSliceDatabase
} from "./vertical-slice-repository.js";

export { createVerticalSlicePrismaDatabase } from "./vertical-slice-prisma-adapter.js";
