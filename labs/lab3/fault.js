// CSS 555 Lab 3: steady open load on the TeaStore product page, for a fault experiment.
//
// Requests arrive at RATE pages per second for DURATION. Each request gives up after
// TIMEOUT. fault.py runs this with --out csv=..., so that every request is recorded with
// its end time, duration and status, and injects the fault while it runs.
import http from 'k6/http';

const BASE = __ENV.BASE || 'http://webui:8080/tools.descartes.teastore.webui';
const RATE = parseInt(__ENV.RATE || '20');
const DURATION = __ENV.DURATION || '150s';
const TIMEOUT = __ENV.TIMEOUT || '10s';

export const options = {
  scenarios: {
    product_page: {
      executor: 'constant-arrival-rate',
      rate: RATE,
      timeUnit: '1s',
      duration: DURATION,
      preAllocatedVUs: 50,
      maxVUs: 600,             // if k6 runs out of workers, requests are DROPPED and counted
    },
  },
};

export default function () {
  const id = 7 + Math.floor(Math.random() * 500);
  http.get(`${BASE}/product?id=${id}`, { timeout: TIMEOUT });
}
