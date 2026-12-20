import type { RequestHandler } from "@sveltejs/kit";
import { env } from "$env/dynamic/private";

const BACKEND = (env.BOTC_BACKEND_URL ?? "http://backend:5000/api").replace(/\/+$/, "");

export const POST: RequestHandler = async ({ request, fetch }) => {
  if (!BACKEND) {
    return new Response(
      JSON.stringify({ error: "BOTC_BACKEND_URL не задан в env" }),
      { status: 500, headers: { "content-type": "application/json" } }
    );
  }

  try {
    const body = await request.json(); // { script: Array }
    if (!body || !Array.isArray(body)) {
      return new Response(
        JSON.stringify({
          error: "Некорректный payload: ожидается { script: [] }",
        }),
        {
          status: 400,
          headers: { "content-type": "application/json" },
        }
      );
    }

    // Прокидываем на бэкенд (подставь реальный путь)
    const resp = await fetch(`${BACKEND}/translate`, {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify(body),
    });

    const data = await resp.text();
    return new Response(data, {
      status: resp.status,
      headers: {
        "content-type": resp.headers.get("content-type") ?? "application/json",
      },
    });
  } catch (e: any) {
    return new Response(
      JSON.stringify({ error: e?.message ?? "Internal error" }),
      {
        status: 500,
        headers: { "content-type": "application/json" },
      }
    );
  }
};
