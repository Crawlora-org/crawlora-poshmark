use crawlora_poshmark::{Client, ModelPoshmarkSearchResponseDoc, PoshmarkSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .poshmark
        .search(PoshmarkSearchParams {
            query: Some("denim jacket".to_owned()),
            ..Default::default()
        })
        .await?;
    let data: ModelPoshmarkSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
