// CSS 555 Lab 1: open load on the TeaStore product page.
//
// Requests arrive at a set RATE (pages per second) for DURATION, whether or not earlier
// ones have been answered: k6's "constant-arrival-rate" executor. Each request is one
// product page, for a product chosen at random.
//
// Run it through run-test.py, which also reads each container's processor time.
import http from 'k6/http';
import { check } from 'k6';

const BASE = __ENV.BASE || 'http://webui:8080/tools.descartes.teastore.webui';
const RATE = parseInt(__ENV.RATE || '10');          // pages per second
const DURATION = __ENV.DURATION || '60s';
const PRODUCTS = 500;                               // product ids 7 .. 506
const FIRST_ID = 7;

export const options = {
  scenarios: {
    product_page: {
      executor: 'constant-arrival-rate',
      rate: RATE,
      timeUnit: '1s',
      duration: DURATION,
      gracefulStop: '5s',      // at the end, wait at most this long for answers still outstanding
      preAllocatedVUs: 50,     // k6 needs a worker for every request in flight
      maxVUs: 1000,            // if it runs out, requests are DROPPED and counted
    },
  },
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

// Write the whole summary as JSON for run-test.py; print nothing else.
export function handleSummary(data) {
  return { '/lab/out/summary.json': JSON.stringify(data) };
}
