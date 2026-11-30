/// Implement with an application-owned cache or the selected local database.
abstract interface class OfflineStore<T> {
  Future<T?> read(String key);
  Future<void> write(String key, T value);
}
