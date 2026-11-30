import 'dart:convert';
import 'dart:developer' as developer;

void logAppEvent(String event, {Map<String, Object?> fields = const {}}) {
  developer.log(jsonEncode({'event': event, 'fields': fields}), name: 'app');
}
