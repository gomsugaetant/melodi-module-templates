// @ts-nocheck
import { MelodiStore } from '/static/base/melodiJS/index.js';
import type { __MODULE_ENTITY_PASCAL__Record, __MODULE_PASCAL__State } from './types.js';

const API_URL = '/api/__MODULE_SLUG__/__MODULE_ENTITY__s';
const CACHE_TAG = '__MODULE_SLUG__.__MODULE_ENTITY__s';

export const store = new MelodiStore({
  state: {
    items: [],
    total: 0,
    loading: false,
    error: null,
  } as __MODULE_PASCAL__State,
  mutations: {
    SET_LOADING(state: __MODULE_PASCAL__State, v: boolean) {
      state.loading = v;
    },
    SET_ITEMS(state: __MODULE_PASCAL__State, payload: { items: __MODULE_ENTITY_PASCAL__Record[]; total: number }) {
      state.items = payload.items || [];
      state.total = payload.total || 0;
      state.loading = false;
    },
    SET_ERROR(state: __MODULE_PASCAL__State, msg: string | null) {
      state.error = msg;
      state.loading = false;
    },
  },
  actions: {
    async fetchItems({ commit }, query = '') {
      commit('SET_LOADING', true);
      try {
        const qs = query ? `?q=${encodeURIComponent(query)}` : '';
        const res = await window.melodi.api.get(`${API_URL}${qs}`, {
          cache: 'stale-while-revalidate',
          tags: [CACHE_TAG],
        });
        const data = res?.data || res || {};
        commit('SET_ITEMS', { items: data.items || [], total: data.total || 0 });
      } catch (err) {
        window.melodi?.errorTracker?.captureException(err, { module: '__MODULE_SLUG__' });
        commit('SET_ERROR', String((err as Error)?.message || err));
      }
    },
    async saveItem({ dispatch }, payload: Partial<__MODULE_ENTITY_PASCAL__Record>) {
      const isUpdate = Boolean(payload.id);
      const url = isUpdate ? `${API_URL}/${encodeURIComponent(String(payload.id))}` : API_URL;
      if (isUpdate) {
        await window.melodi.api.put(url, payload);
      } else {
        await window.melodi.api.post(url, payload);
      }
      window.melodi?.cache?.invalidateTags?.([CACHE_TAG]);
      await dispatch('fetchItems');
    },
    async deleteItem({ dispatch }, id: string) {
      await window.melodi.api.delete(`${API_URL}/${encodeURIComponent(id)}`);
      window.melodi?.cache?.invalidateTags?.([CACHE_TAG]);
      await dispatch('fetchItems');
    },
  },
});
