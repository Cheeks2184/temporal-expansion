/* Linux/glibc, full-precision CLASS lensing on a memory-limited host.
 * Keep the original executable and arithmetic. Back its single multi-GiB
 * allocation with an unnamed scratch file so clean pages can be reclaimed.
 * Load only in the one-thread spectrum-generation process. */
#define _GNU_SOURCE
#include <errno.h>
#include <fcntl.h>
#include <stdint.h>
#include <stdlib.h>
#include <sys/mman.h>
#include <sys/statvfs.h>
#include <unistd.h>

extern void *__libc_malloc(size_t);
extern void __libc_free(void *);
static void *mapped_buffer;
static size_t mapped_bytes;

void *malloc(size_t bytes) {
    const uint64_t gib = UINT64_C(1) << 30;
    if (bytes < 3 * gib)
        return __libc_malloc(bytes);
    if (mapped_buffer || bytes > 7 * gib) {
        errno = ENOMEM;
        return NULL;
    }
    int fd = open("/tmp", O_TMPFILE | O_RDWR, 0600);
    if (fd < 0)
        return NULL;
    struct statvfs fs;
    if (fstatvfs(fd, &fs) || (uint64_t)fs.f_bavail * fs.f_frsize < bytes + 2 * gib) {
        close(fd);
        errno = ENOSPC;
        return NULL;
    }
    int error = posix_fallocate(fd, 0, (off_t)bytes);
    if (error) {
        close(fd);
        errno = error;
        return NULL;
    }
    void *buffer = mmap(NULL, bytes, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    close(fd);
    if (buffer == MAP_FAILED)
        return NULL;
    mapped_buffer = buffer;
    mapped_bytes = bytes;
    return buffer;
}

void free(void *pointer) {
    if (pointer && pointer == mapped_buffer) {
        munmap(pointer, mapped_bytes);
        mapped_buffer = NULL;
        mapped_bytes = 0;
        return;
    }
    __libc_free(pointer);
}
