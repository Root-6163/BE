This practical covers **Digital Forensics for File & Partition Recovery** in Linux (Ubuntu) using **The Sleuth Kit (TSK)**, **TestDisk**, **PhotoRec**, **Scalpel**, and **Python forensic carving**.

Below is a deep-dive explanation of every recovery mechanism, the exact terminal commands, a Python forensic recovery script (to satisfy the "Write a computer forensic application program" problem statement), and answers to all 9 review questions.

---

### Part 1: Deep Technical Understanding — Why Deleted Files & Partitions Can Be Recovered

When you permanently delete a file (`rm -rf` or `Shift + Delete`) or delete a partition (`fdisk`), **the operating system does not erase the actual 1s and 0s on the storage drive**. Erasing gigabytes of data immediately would be too slow. Instead:

1. **At the File Level (`ext4` / `NTFS`):**
* **In `ext4` (Linux):** Every file is tracked by an **Inode** (which stores metadata: permissions, timestamps, size, and pointers to raw data blocks). When you delete a file, the OS marks the Inode as free (`link count = 0`), sets the deletion timestamp (`dtime`), clears block pointers, and marks those data blocks as "unallocated" in the block bitmap. The **raw data blocks remain untouched** until new data overwrites them.
* **In `NTFS` (Windows):** The Master File Table (**MFT**) record simply flips a single status flag from `In-Use (0x01)` to `Deleted (0x00)`.


2. **At the Partition Level (`MBR` / `GPT`):**
* Partitions are defined in a tiny **Partition Table** at the very beginning of the disk (Sector `0` in MBR, or Sectors `1–33` in GPT). Deleting a partition simply zeroes out its 16-byte entry in the partition table. The actual filesystem superblocks, directories, and files inside that region remain intact on the disk.



---

### Part 2: Deep-Dive into Each Recovery Method

#### **Method 1: GUI Trash Inspection (`~/.local/share/Trash`)**

* **How it works:** When a file is deleted via a desktop file manager (not `rm` in terminal), Linux moves it rather than unlinking its inode.
* **Internal Structure:** Inside `~/.local/share/Trash/`, Linux maintains two subdirectories:
1. `files/`: Holds the actual intact file.
2. `info/`: Holds a `.trashinfo` metadata text file recording the original file path and exact deletion timestamp (useful in forensics to prove when a user tried to hide evidence).



---

#### **Method 2: File Carving via PhotoRec / Scalpel (Metadata-Independent Recovery)**

* **When it is used:** When the filesystem metadata (Inodes, Superblock, or MFT) is wiped, corrupted, or formatted.
* **How File Carving works:** Every file format begins with a unique hexadecimal signature (**Magic Bytes / Header**) and often ends with a specific **Footer**:
* **JPEG:** Header `FF D8 FF` $\rightarrow$ Footer `FF D9`
* **PDF:** Header `25 50 44 46` (`%PDF`) $\rightarrow$ Footer `25 25 45 4F 46` (`%%EOF`)
* **PNG:** Header `89 50 4E 47 0D 0A 1A 0A` $\rightarrow$ Footer `49 45 4E 44 AE 42 60 82`
* **ZIP / DOCX:** Header `50 4B 03 04` (`PK..`)


* **PhotoRec Execution Steps:**
```bash
sudo apt-get update && sudo apt-get install testdisk -y
sudo photorec

```


1. Select the target disk (e.g., `/dev/sdb` or a forensic `.dd` disk image).
2. Select the partition and filesystem type (`ext2/ext3/ext4` or `Other` for FAT/NTFS).
3. Choose **`Free`** (scans only unallocated space for deleted files—faster) or **`Whole`** (scans the entire partition—used when the filesystem is corrupted).
4. Select a destination folder on a **different physical drive** (to avoid overwriting the deleted blocks you are trying to rescue) and press **`C`**.



---

#### **Method 3: Metadata-Based Recovery via The Sleuth Kit (TSK)**

* **How it works:** Unlike PhotoRec (which ignores filenames and folder paths), **The Sleuth Kit (`fls`, `icat`, `ils`, `mmls`)** inspects intact or partially intact Inodes/MFT entries to recover deleted files **with their original filenames and timestamps**.
* **Step-by-Step TSK Commands:**
```bash
# 1. List deleted files (-d) recursively (-r) and display their Inode numbers
sudo fls -r -d /dev/sdb1
# Sample Output: r/r * 14: secret_notes.txt  (The '*' marks a deleted entry, '14' is the Inode)

# 2. Extract the raw data blocks linked to Inode 14 into a recovered file
sudo icat /dev/sdb1 14 > /tmp/recovered_secret_notes.txt

# 3. Verify the recovered content
cat /tmp/recovered_secret_notes.txt

```



---

#### **Method 4: Partition Creation, Deletion & Recovery via `fdisk` and `TestDisk**`

*(Note: Always test on a secondary drive like `/dev/sdb` or a virtual disk image—never on your active OS partition `/dev/sda`!)*

1. **Create & Format a Test Partition:**
```bash
sudo fdisk /dev/sdb
# Inside fdisk: press 'n' (new) -> 'p' (primary) -> '1' -> Enter -> Enter -> 'w' (write & exit)
sudo mkfs.ext4 /dev/sdb1
sudo mkdir -p /mnt/forensic_disk
sudo mount /dev/sdb1 /mnt/forensic_disk
echo "Confidential Forensic Evidence 2026" | sudo tee /mnt/forensic_disk/evidence.txt

```


2. **Simulate Accidental Partition Deletion:**
```bash
sudo umount /mnt/forensic_disk
sudo fdisk /dev/sdb
# Inside fdisk: press 'p' (view partition) -> 'd' (delete partition 1) -> 'w' (write & exit)
sudo fdisk -l /dev/sdb   # Confirms partition table is now empty

```


3. **Recover Deleted Partition using TestDisk:**
```bash
sudo testdisk /dev/sdb

```


* Select **Proceed** $\rightarrow$ Select Partition Table type (**Intel/PC** for MBR or **EFI GPT**) $\rightarrow$ Select **Analyse** $\rightarrow$ **Quick Search**.
* TestDisk scans disk cylinders/sectors for orphaned filesystem **Superblocks** (ext4) or **Boot Sectors** (NTFS/FAT), locates the deleted `Linux` partition boundaries, and highlights it in green.
* Press **`Enter`** $\rightarrow$ Select **`Write`** $\rightarrow$ Confirm with **`Y`** to rewrite the partition table entry.
* Run `sudo partprobe /dev/sdb` and `sudo mount /dev/sdb1 /mnt/forensic_disk`—`evidence.txt` is completely restored.



---

### Part 3: Python Forensic Application Program (File Carving & Partition Table Parser)

Since your problem statement says *"Write a computer forensic application program for Recovering permanent Deleted Files and Deleted Partitions,"* you can use this self-contained Python program in Eclipse/VS Code to demonstrate:

1. **MBR Partition Table Analysis:** Reads Sector 0 (`512` bytes) of a disk image to inspect partition entries and detect deleted/unallocated partition slots.
2. **Forensic File Carving:** Scans raw unallocated disk bytes for magic headers/footers (`JPEG`, `PDF`, `PNG`) and carves out permanently deleted files.

```python
import os
import struct

# =====================================================================
# PART A: CREATE A SIMULATED RAW DISK IMAGE WITH PARTITION & DELETED FILES
# =====================================================================
def create_sample_disk_image(image_path="forensic_disk.img"):
    # Create a 64 KB simulated raw disk image filled with zero bytes
    disk_data = bytearray(65536)

    # 1. Write a valid MBR Boot Signature (0x55AA) at bytes 510-511
    disk_data[510] = 0x55
    disk_data[511] = 0xAA

    # 2. Simulate an active Linux Partition Entry #1 at offset 446 (16 bytes)
    # Status=0x80 (Bootable), Type=0x83 (Linux ext4), Start LBA=2048, Sectors=102400
    part1 = struct.pack("<B3sB3sII", 0x80, b"\x00\x02\x00", 0x83, b"\xfe\xff\xff", 2048, 102400)
    disk_data[446:462] = part1

    # 3. Embed a "deleted" PDF file in unallocated sectors (offset 4096)
    deleted_pdf = b"%PDF-1.4\n1 0 obj << /Title (Confidential Evidence) >> endobj\n%%EOF"
    disk_data[4096 : 4096 + len(deleted_pdf)] = deleted_pdf

    # 4. Embed a "deleted" JPEG file in unallocated sectors (offset 12288)
    deleted_jpg = b"\xff\xd8\xff\xe0\x00\x10JFIF_SIMULATED_IMAGE_BYTES\xff\xd9"
    disk_data[12288 : 12288 + len(deleted_jpg)] = deleted_jpg

    with open(image_path, "wb") as f:
        f.write(disk_data)
    print(f"[+] Created simulated forensic disk image: '{image_path}' ({len(disk_data)} bytes)\n")


# =====================================================================
# PART B: INSPECT MBR PARTITION TABLE STRUCTURE (SECTOR 0)
# =====================================================================
def analyze_mbr_partitions(image_path):
    print("=" * 60)
    print("        MBR PARTITION TABLE FORENSIC ANALYSIS")
    print("=" * 60)
    with open(image_path, "rb") as f:
        mbr = f.read(512)

    signature = mbr[510:512]
    if signature != b"\x55\xaa":
        print("[-] Invalid MBR signature! Partition table may be wiped.")
        return

    print("[+] Valid MBR Signature (0x55AA) detected at Sector 0.\n")
    partition_types = {
        0x00: "Empty / Deleted Partition Slot",
        0x07: "Windows NTFS / exFAT",
        0x83: "Linux Native (ext2/ext3/ext4)",
        0x82: "Linux Swap",
        0xEE: "GPT Protective MBR"
    }

    for i in range(4):
        offset = 446 + (i * 16)
        entry = mbr[offset : offset + 16]
        status, _, part_type, _, start_lba, total_sectors = struct.unpack("<B3sB3sII", entry)
        desc = partition_types.get(part_type, f"Unknown (0x{part_type:02X})")
        print(f"Partition {i + 1}: Type = {desc:<32} | Start LBA = {start_lba:<6} | Sectors = {total_sectors}")
    print()


# =====================================================================
# PART C: FILE CARVING ENGINE (RECOVER PERMANENTLY DELETED FILES)
# =====================================================================
def carve_deleted_files(image_path, output_dir="recovered_files"):
    os.makedirs(output_dir, exist_ok=True)
    with open(image_path, "rb") as f:
        raw_bytes = f.read()

    # Signatures: (Extension, Header Magic Bytes, Footer Magic Bytes)
    signatures = [
        ("pdf", b"%PDF", b"%%EOF"),
        ("jpg", b"\xff\xd8\xff", b"\xff\xd9"),
    ]

    print("=" * 60)
    print("          FORENSIC FILE CARVING RECOVERY")
    print("=" * 60)
    recovered_count = 0

    for ext, header, footer in signatures:
        start = 0
        while True:
            header_idx = raw_bytes.find(header, start)
            if header_idx == -1:
                break
            footer_idx = raw_bytes.find(footer, header_idx)
            if footer_idx == -1:
                break

            end_idx = footer_idx + len(footer)
            carved_data = raw_bytes[header_idx:end_idx]
            recovered_count += 1
            out_file = os.path.join(output_dir, f"carved_{recovered_count}.{ext}")

            with open(out_file, "wb") as out:
                out.write(carved_data)

            print(f"[+] Recovered '{out_file}' | Offset: {header_idx} -> {end_idx} | Size: {len(carved_data)} bytes")
            start = end_idx

    print(f"\nTotal Permanently Deleted Files Recovered: {recovered_count}")


if __name__ == "__main__":
    img = "forensic_disk.img"
    create_sample_disk_image(img)
    analyze_mbr_partitions(img)
    carve_deleted_files(img)

```

---

### Part 4: Answers to All 9 Review Questions (For Journal & Viva)

1. **What are different types of file systems?**
* **Linux:** `ext2`, `ext3`, `ext4` (default in Ubuntu; journaling, supports up to 1 EB), `XFS`, `Btrfs`.
* **Windows:** `FAT16`, `FAT32` (max 4 GB file size), `exFAT` (flash drives/SD cards), `NTFS` (default in Windows; journaling, ACL permissions, supports up to 16 EB), `ReFS`.
* **macOS:** `HFS+`, `APFS` (Apple File System).


2. **Explain the use of partitions and its structure.**
* **Use:** Partitioning divides a single physical storage drive into isolated logical sections so multiple operating systems can coexist, OS files remain separated from user data, and filesystem corruption in one partition does not affect others.
* **Structure:**
* **MBR (Master Boot Record — Legacy):** Located in the first 512 bytes (Sector 0) of the disk: `446 bytes` bootloader code + `64 bytes` partition table (4 primary entries $\times$ 16 bytes each) + `2 bytes` boot signature (`0x55AA`). Supports disks up to 2 TB.
* **GPT (GUID Partition Table — Modern UEFI):** Stores protective MBR at LBA 0, primary GPT header at LBA 1, partition entries at LBA 2–33 (up to 128 partitions), and a backup GPT header at the very end of the disk.




3. **What is the importance of file recovery in forensics?**
* Suspects frequently delete incriminating documents, browser histories, chat logs, or wipe disk partitions to destroy evidence. Forensic file recovery extracts deleted files from unallocated disk space without altering the original drive, preserving legally admissible evidence for investigations.


4. **What are the different ways to recover a deleted file?**
* **Method 1:** Restore from GUI Trash (`~/.local/share/Trash/files`) or Windows Recycle Bin.
* **Method 2 (Metadata-based):** Use **The Sleuth Kit (`fls` + `icat`)** or **Autopsy** to locate unallocated Inodes/MFT entries and extract intact file blocks.
* **Method 3 (File Carving):** Use **PhotoRec** or **Scalpel** to scan raw unallocated sectors for file headers and footers when filesystem metadata is damaged or formatted.


5. **What are the different ways to recover a deleted partition?**
* **Linux CLI:** Use **TestDisk** (`sudo testdisk`) to scan disk sectors for backup filesystem superblocks/boot sectors and rewrite the lost partition entry back to the MBR/GPT table.
* **GUI / Commercial Tools:** GParted (`Attempt Data Rescue`), EaseUS Partition Recovery, AOMEI Partition Assistant, or Disk Drill.


6. **What is the path of the Trash folder in Ubuntu?**
* `~/.local/share/Trash` (full path: `/home/<username>/.local/share/Trash`), which contains two folders: `files` (deleted items) and `info` (`.trashinfo` deletion timestamps and original paths).


7. **How to see hidden files and the filesystem of Ubuntu?**
* **Hidden files (files starting with `.`):** Run `ls -la` in terminal, or press **`Ctrl + H`** inside the Ubuntu Files (Nautilus) GUI.
* **Mounted filesystems & disk partitions:** Run `df -Th` (shows filesystem types like `ext4`, `tmpfs`, and mount points), `lsblk -f`, or `sudo fdisk -l`.


8. **What are the main directories of Ubuntu (Linux Filesystem Hierarchy Standard)?**
* `/` (Root directory), `/bin` & `/usr/bin` (user binaries/commands), `/sbin` (system admin binaries), `/etc` (system configuration files), `/home` (user personal directories), `/var` (variable logs, spool, databases), `/dev` (device files like `/dev/sda`), `/mnt` & `/media` (temporary/removable mount points), `/tmp` (temporary files), and `/boot` (kernel and GRUB bootloader).


9. **How to list different files and what are the various options of the `ls` command?**
* `ls` lists directory contents. Common options:
* `ls -l`: Long listing format (permissions, links, owner, group, size, timestamp).
* `ls -a`: Shows all files, including hidden dotfiles (`.` and `..`).
* `ls -lh`: Human-readable file sizes (`KB`, `MB`, `GB`).
* `ls -i`: Displays the **Inode number** of each file (crucial for Sleuth Kit forensics).
* `ls -lt` / `ls -ltr`: Sorts files by modification time (newest first / oldest first).
* `ls -R`: Lists subdirectories recursively.
