/* ~~/src/lib.rs */

#[cfg(test)]
mod tests {
  use postgres::{Client, NoTls};
  use testcontainers::ImageExt;
  use testcontainers::runners::SyncRunner;
  use testcontainers_modules::postgres::Postgres;
  #[test]
  fn test_connect_to_database() -> anyhow::Result<()> {
    let container = Postgres::default().with_tag("18.3").start()?;
    let url: &str = &format!(
      "postgres://postgres:postgres@127.0.0.1:{}/postgres",
      container.get_host_port_ipv4(5432)?
    );
    let mut connection = Client::connect(url, NoTls).unwrap();
    let rows = connection.query("select version()", &[]).unwrap();
    let version: String = rows[0].get(0);
    assert!(version.starts_with("PostgreSQL 18.3"));
    Ok(())
  }
}
