namespace Concept

-- Concept: Trash
-- Purpose: Allow restoration of deleted items.
structure Trash (Item : Type) where
  items : List Item

-- Action: Delete
-- Operational Principle: Moving an item to trash preserves it for potential restore.
def delete (t : Trash Item) (i : Item) : Trash Item :=
  { t with items := i :: t.items }

-- Action: Restore
def restore (t : Trash Item) (i : Item) : (Trash Item × Bool) :=
  if t.items.contains i then
    ({ t with items := t.items.erase i }, true)
  else
    (t, false)

end Concept
