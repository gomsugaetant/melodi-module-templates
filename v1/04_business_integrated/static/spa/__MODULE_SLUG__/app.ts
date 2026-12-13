// @ts-nocheck
import { createApp } from '/static/base/melodiJS/index.js';
import { store } from './store.js';
import type { __MODULE_ENTITY_PASCAL__Record } from './types.js';

const App = {
  delimiters: ['[[', ']]'],
  template: { el: '#tpl-__MODULE_SLUG__-root' },
  data() {
    return {
      search: '',
      searchTimer: null as number | null,
      showForm: false,
      saving: false,
      form: { id: '', code: '', name: '', description: '', is_active: true },
    };
  },
  computed: {
    items(): __MODULE_ENTITY_PASCAL__Record[] {
      return store.state.items;
    },
    total(): number {
      return store.state.total;
    },
    loading(): boolean {
      return store.state.loading;
    },
  },
  methods: {
    refresh() {
      void store.dispatch('fetchItems', this.search);
    },
    onSearchInput() {
      if (this.searchTimer !== null) window.clearTimeout(this.searchTimer);
      this.searchTimer = window.setTimeout(() => this.refresh(), 300);
    },
    openCreate() {
      this.form = { id: '', code: '', name: '', description: '', is_active: true };
      this.showForm = true;
    },
    openEdit(item: __MODULE_ENTITY_PASCAL__Record) {
      this.form = { ...item };
      this.showForm = true;
    },
    closeForm() {
      this.showForm = false;
    },
    async submitForm() {
      this.saving = true;
      try {
        window.melodi?.errorTracker?.addBreadcrumb('__MODULE_SLUG__', 'submitForm', { isUpdate: Boolean(this.form.id) });
        await store.dispatch('saveItem', { ...this.form });
        this.showForm = false;
      } catch (err) {
        window.melodi?.errorTracker?.captureException(err, { module: '__MODULE_SLUG__' });
      } finally {
        this.saving = false;
      }
    },
    async removeItem(item: __MODULE_ENTITY_PASCAL__Record) {
      if (!window.confirm(`Supprimer "${item.name}" ?`)) return;
      try {
        await store.dispatch('deleteItem', item.id);
      } catch (err) {
        window.melodi?.errorTracker?.captureException(err, { module: '__MODULE_SLUG__' });
      }
    },
  },
  mounted() {
    this.refresh();
  },
};

document.addEventListener('DOMContentLoaded', () => {
  const el = document.getElementById('__MODULE_SLUG__-app');
  if (el) {
    createApp(App).mount(el);
  }
});
