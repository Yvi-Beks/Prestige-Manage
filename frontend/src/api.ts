const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000/api";
export async function apiRequest<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = localStorage.getItem("access_token");
  const response = await fetch(`${API_URL}${path}`, { ...options, headers: {"Content-Type":"application/json", ...(token ? {Authorization:`Bearer ${token}`} : {}), ...options.headers} });
  if (!response.ok) {
    const payload = await response.json().catch(() => ({}));
    throw new Error(payload.detail ?? JSON.stringify(payload) ?? "Une erreur est survenue.");
  }
  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}
export type Property = {id:number;title:string;city:string;address:string;nightly_price:string;capacity:number;status:string};
export type Booking = {id:number;property_title:string;start_date:string;end_date:string;guests:number;status:string};
