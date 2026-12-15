// CSS 555 Lab 2: how much can the store serve? Closed load at saturation.
//
// VUS virtual users each request a product page, wait for the answer, and immediately
// request another. With more users than the store can serve at once, the store is kept
// saturated and the completed pages per second are its CAPACITY in this configuration.
// (Closed load is the right tool here: the question is the maximum, not the response
// time at a stated arrival rate.)
//
// The name "webui" resolves to every WebUI instance. Each virtual user opens its own
// connection, and k6 picks an instance at random for it, so the users spread over the
// instances.
import http from 'k6/http';
import { check } from 'k6';

const BASE = __ENV.BASE || 'http://webui:8080/tools.descartes.teastore.webui';
const PRODUCTS = 500;
const FIRST_ID = 7;

export const options = {
  scenarios: {
    saturate: {
      executor: 'constant-vus',
      vus: parseInt(__ENV.VUS || '48'),
      duration: __ENV.DURATION || '60s',
    },
  },
  dns: { ttl: '0', select: 'random' },
  summaryTrendStats: ['avg', 'med', 'p(90)', 'p(99)', 'max'],
};

// What counts as a correct answer. Anything else is counted as a failed check.
function statusIs200(response) {
  return response.status === 200;
}

export default function () {
  const id = FIRST_ID + Math.floor(Math.random() * PRODUCTS);
  const res = http.get(`${BASE}/product?id=${id}`, { timeout: '30s' });
  check(res, { 'status is 200': statusIs200 });
}

export function handleSummary(data) {
  return { '/lab/out/summary.json': JSON.stringify(data) };
}
