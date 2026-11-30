class HomeContent {
  const HomeContent(this.sections);

  final List<String> sections;
}

abstract interface class HomeRepository {
  HomeContent load();
}
