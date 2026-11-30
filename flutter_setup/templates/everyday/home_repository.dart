import '../domain/home_content.dart';

class LocalHomeRepository implements HomeRepository {
  const LocalHomeRepository();

  @override
  HomeContent load() => const HomeContent(['Welcome', 'Getting started']);
}
