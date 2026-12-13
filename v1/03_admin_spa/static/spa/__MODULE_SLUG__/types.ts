export interface __MODULE_ENTITY_PASCAL__Record {
  id: string;
  code: string;
  name: string;
  description: string;
  is_active: boolean;
  created_at?: string | null;
  updated_at?: string | null;
}

export interface __MODULE_PASCAL__State {
  items: __MODULE_ENTITY_PASCAL__Record[];
  total: number;
  loading: boolean;
  error: string | null;
}
