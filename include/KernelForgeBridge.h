#pragma once
/*
 * KernelForgeBridge.h - Public x64 C++ Application Interface (ABI v2.1)
 * Compatible with Windows 10/11 HVCI-safe WinUSB & UMDF 2.0 packages.
 * Full compiled x64 bridge DLL & package synthesis: https://kernelforge-studio.pages.dev/
 */
#include <stdint.h>
#include <stddef.h>
#ifdef __cplusplus
extern "C" {
#endif
#if defined(_WIN32)
  #define KF_CALL __stdcall
  #ifdef KERNELFORGE_EXPORTS
    #define KF_API __declspec(dllexport)
  #else
    #define KF_API __declspec(dllimport)
  #endif
#else
  #define KF_CALL
  #define KF_API
#endif
typedef void* KF_HANDLE;
typedef enum KF_STATUS {
    KF_OK = 0, KF_ERR_INVALID_PARAM = -1, KF_ERR_DEVICE_NOT_FOUND = -2,
    KF_ERR_LICENSE_MISMATCH = -3, KF_ERR_IO_TIMEOUT = -4,
    KF_ERR_PIPE_STALLED = -5, KF_ERR_HVCI_POLICY_BLOCK = -6
} KF_STATUS;
typedef struct KF_DEVICE_DESC {
    uint16_t vendor_id; uint16_t product_id; uint16_t polling_hz;
    uint8_t bulk_in_ep; uint8_t bulk_out_ep; uint8_t interface_index;
} KF_DEVICE_DESC;
KF_API KF_STATUS KF_CALL KF_VerifyHardwareLicenseGate(uint16_t vendor_id, uint16_t product_id, const char* license_key);
KF_API KF_STATUS KF_CALL KF_OpenDevice(const KF_DEVICE_DESC* desc, KF_HANDLE* out_handle);
KF_API KF_STATUS KF_CALL KF_BulkWrite(KF_HANDLE handle, const uint8_t* buffer, size_t length, uint32_t timeout_ms, size_t* bytes_written);
KF_API KF_STATUS KF_CALL KF_BulkRead(KF_HANDLE handle, uint8_t* buffer, size_t length, uint32_t timeout_ms, size_t* bytes_read);
KF_API void KF_CALL KF_CloseDevice(KF_HANDLE handle);
#ifdef __cplusplus
}
#endif
