# ── Definisi Node ──────────────────────────────────────
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None   # pointer ke node berikutnya


# ── Definisi Linked List ───────────────────────────────
class LinkedList:

    def __init__(self):
        self.head = None   # kepala / node pertama

    # INSERT di depan → O(1)
    def insert_depan(self, data):
        node_baru = Node(data)
        node_baru.next = self.head
        self.head = node_baru

    # INSERT di belakang → O(n)
    def insert_belakang(self, data):
        node_baru = Node(data)
        if self.head is None:
            self.head = node_baru
            return
        saat_ini = self.head
        while saat_ini.next is not None:   # traversal sampai ujung
            saat_ini = saat_ini.next
        saat_ini.next = node_baru

    # DELETE berdasarkan nilai → O(n)
    def delete(self, data):
        saat_ini = self.head
        if saat_ini and saat_ini.data == data:
            self.head = saat_ini.next
            return
        sebelumnya = None
        while saat_ini and saat_ini.data != data:
            sebelumnya = saat_ini
            saat_ini = saat_ini.next
        if saat_ini is None:
            print("Data tidak ditemukan")
            return
        sebelumnya.next = saat_ini.next

    # SEARCH → O(n)
    def search(self, data):
        saat_ini = self.head
        posisi = 0
        while saat_ini:
            if saat_ini.data == data:
                return posisi
            saat_ini = saat_ini.next
            posisi += 1
        return -1

    # TAMPILKAN semua node
    def tampilkan(self):
        elemen = []
        saat_ini = self.head
        while saat_ini:
            elemen.append(str(saat_ini.data))
            saat_ini = saat_ini.next
        print(" -> ".join(elemen) + " -> None")

ll = LinkedList()
ll.insert_belakang(10)
ll.insert_belakang(20)
ll.insert_belakang(30)
ll.insert_depan(5)
ll.tampilkan()          # 5 -> 10 -> 20 -> 30 -> None

ll.delete(20)
ll.tampilkan()          # 5 -> 10 -> 30 -> None

print(ll.search(10))    # 1