import type { createApp } from "../../apps/api/src/app.js";

export function apiClient(app: ReturnType<typeof createApp>) {
  const call = (method: string, path: string, token?: string, body?: unknown) => {
    const headers: Record<string, string> = token ? { Authorization: `Bearer ${token}` } : {};
    const isForm = body instanceof FormData;
    if (body !== undefined && !isForm) headers["Content-Type"] = "application/json";
    return app.request(path, {
      method,
      headers,
      body: body === undefined ? undefined : isForm ? body : JSON.stringify(body)
    });
  };

  const register = async (email: string) => {
    const res = await call("POST", "/auth/register", undefined, {
      email,
      password: "test-password-123"
    });
    return ((await res.json()) as { token: string }).token;
  };

  const upload = (token: string, workspaceId: string, name: string, type: string) => {
    const form = new FormData();
    form.set("file", new File([new Uint8Array([1, 2, 3])], name, { type }));
    return call("POST", `/workspaces/${workspaceId}/assets`, token, form);
  };

  return { call, register, upload };
}
