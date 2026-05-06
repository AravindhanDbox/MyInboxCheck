import { Component, inject, afterNextRender } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ItemsService, Item } from '../../services/items';

@Component({
  selector: 'app-items',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './items.html',
  styleUrl: './items.scss'
})
export class ItemsComponent {
  items: Item[] = [];
  newName = '';
  newDescription = '';
  loading = false;
  error = '';

  private itemsService = inject(ItemsService);

  constructor() {
    afterNextRender(() => {
      this.loadItems();
    });
  }

  loadItems(): void {
    this.loading = true;
    this.itemsService.getItems().subscribe({
      next: (data: Item[]) => {
        this.items = data;
        this.loading = false;
      },
      error: () => {
        this.error = 'Failed to load items';
        this.loading = false;
      }
    });
  }

  addItem(): void {
    if (!this.newName.trim()) return;
    this.itemsService.createItem(this.newName, this.newDescription).subscribe({
      next: () => {
        this.newName = '';
        this.newDescription = '';
        this.loadItems();
      },
      error: () => {
        this.error = 'Failed to add item';
      }
    });
  }
}